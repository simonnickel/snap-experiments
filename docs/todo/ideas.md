# Ideas

- **Runs without the source of a package**: Let a run use a package from its documentation alone, to show whether the documentation is enough. The documentation lies in the same repository as the source, and a build downloads the source as well, so the run needs a copy of the documentation and has to be kept from the rest. It also needs an input that uses a package instead of changing it. Open is whether doc comments count as documentation, since they are part of the source.
