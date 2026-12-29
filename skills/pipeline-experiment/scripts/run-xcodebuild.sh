#!/usr/bin/env bash
set -uo pipefail

# Runs xcodebuild for a run of an experiment, since tests started by xcodebuild need a pseudo terminal, which the
# sandbox of Claude Code does not allow. It is the only command of a run outside of that sandbox, so it applies one of
# its own: xcodebuild and the tests write only to the folder and the temporary folder of the run and to the folders of Xcode and SwiftPM, and read
# nothing else in the home folder. It does not limit the network.
#
# experiment.py copies it into the folder of the run, next to the clone, where the run can execute but not change it. The
# run is told to use it. The link `tmp` next to it leads to the temporary folder of the run.
#
# Prints the errors and the result of the tests, and the path of the full log.
# Usage: run-xcodebuild.sh <folder> <argument of xcodebuild> ...
#   <folder>  The folder of the package or the project, in the clone or in the temporary folder of the run.

RUN="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[[ $# -ge 2 ]] || { echo "Usage: run-xcodebuild.sh <folder> <argument of xcodebuild> ..." >&2; exit 2; }
FOLDER="$(cd -P "$1" 2>/dev/null && pwd)"
TEMPORARY="$(cd -P "$RUN/tmp" 2>/dev/null && pwd)" || { echo "run-xcodebuild.sh: no temporary folder" >&2; exit 2; }
case "$FOLDER" in
    "$RUN"/* | "$TEMPORARY"/*) ;;
    *) echo "run-xcodebuild.sh: $1 is no folder of this run" >&2; exit 2 ;;
esac
shift

# Workaround (Xcode 27.2): Xcode reads asset catalogs through the process `ibtoold` and reuses it for later builds. It
# keeps the sandbox of the run that started it, so the builds of other runs fail with "Operation not permitted". Without
# access to the shared memory `ibd…`, a build does not find it and starts its own.
PROFILE='(version 1)
(allow default)
(deny file-write* (subpath "/Users") (subpath "/Volumes"))
(deny file-read* (subpath (param "HOME")))
(allow file-read-metadata (subpath (param "HOME")))
(allow file-read* file-write*
    (subpath (param "RUN"))
    (subpath (string-append (param "HOME") "/Library/Developer"))
    (subpath (string-append (param "HOME") "/Library/Caches/org.swift.swiftpm"))
    (subpath (string-append (param "HOME") "/Library/org.swift.swiftpm")))
(allow file-read* (literal (string-append (param "HOME") "/.gitconfig")))
(deny ipc-posix-shm* (ipc-posix-name-regex #"^/?ibd"))
(deny file-write* (literal (param "SCRIPT")))'

mkdir -p "$RUN/logs"
LOG="$RUN/logs/xcodebuild-$(date +%H%M%S)-$$.log"
cd "$FOLDER" || exit 2
# xcodebuild rejects the folder without a scheme, such as with `-list`.
DERIVED_DATA=()
[[ " $* " == *" -scheme "* ]] && DERIVED_DATA=(-derivedDataPath "$RUN/DerivedData")
# The compiler and the package manager cannot start their own sandbox inside of this one.
sandbox-exec -D HOME="$(cd -P "$HOME" && pwd)" -D RUN="$RUN" -D SCRIPT="$RUN/$(basename "$0")" -p "$PROFILE" \
    xcodebuild ${DERIVED_DATA[@]+"${DERIVED_DATA[@]}"} -IDEPackageSupportDisableManifestSandbox=YES \
    'OTHER_SWIFT_FLAGS=$(inherited) -disable-sandbox' "$@" > "$LOG" 2>&1 < /dev/null
RESULT=$?
grep -E 'error:|warning:|✘|recorded an issue|Test run with|Fatal error|^\*\* |encountered an error' "$LOG" | cut -c1-400 | sort -u | head -40
[[ " $* " == *" -list "* ]] && sed -n '/Schemes:/,$p' "$LOG"
echo "xcodebuild ended with status $RESULT. Full log: $LOG"
exit $RESULT
