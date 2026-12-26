require 'xcodeproj'
p = Xcodeproj::Project.new('Probe.xcodeproj')
app = p.new_target(:application, 'Probe', :ios, '26.0'); ui = p.new_target(:ui_test_bundle, 'ProbeUI', :ios, '26.0')
app.add_file_references([p.new_file('App/App.swift')]); ui.add_file_references([p.new_file('UITests/T.swift')]); ui.add_dependency(app)
r = p.new(Xcodeproj::Project::Object::XCLocalSwiftPackageReference); r.relative_path = 'snap-core'; p.root_object.package_references << r
d = p.new(Xcodeproj::Project::Object::XCSwiftPackageProductDependency); d.product_name = 'SnapCore'; app.package_product_dependencies << d
f = p.new(Xcodeproj::Project::Object::PBXBuildFile); f.product_ref = d; app.frameworks_build_phase.files << f
[[app,'probe.app'],[ui,'probe.ui']].each { |t,b| t.build_configurations.each { |c| c.build_settings.merge!('PRODUCT_BUNDLE_IDENTIFIER'=>"local.#{b}", 'GENERATE_INFOPLIST_FILE'=>'YES','SWIFT_VERSION'=>'5.0','CODE_SIGNING_ALLOWED'=>'NO','INFOPLIST_KEY_UILaunchScreen_Generation'=>'YES','TARGETED_DEVICE_FAMILY'=>'1,2') } }
ui.build_configurations.each { |c| c.build_settings['TEST_TARGET_NAME']='Probe' }
s = Xcodeproj::XCScheme.new; s.add_build_target(app); s.add_test_target(ui); s.set_launch_target(app); s.save_as('Probe.xcodeproj','Probe')
p.save
