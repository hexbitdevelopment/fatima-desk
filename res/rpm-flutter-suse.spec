Name:       remonti
Version:    1.5.3
Release:    0
Summary:    RPM package
License:    GPL-3.0
URL:        https://github.com/hexbitdevelopment/fatima-desk
Vendor:     Remonti
Requires:   gtk3 libxcb1 libXfixes3 alsa-utils libXtst6 libva2 gstreamer-plugins-base gstreamer-plugin-pipewire
Recommends: libayatana-appindicator3-1 xdotool
Provides:   libdesktop_drop_plugin.so()(64bit), libdesktop_multi_window_plugin.so()(64bit), libfile_selector_linux_plugin.so()(64bit), libflutter_custom_cursor_plugin.so()(64bit), libflutter_linux_gtk.so()(64bit), libscreen_retriever_plugin.so()(64bit), libtray_manager_plugin.so()(64bit), liburl_launcher_linux_plugin.so()(64bit), libwindow_manager_plugin.so()(64bit), libwindow_size_plugin.so()(64bit), libtexture_rgba_renderer_plugin.so()(64bit)

# https://docs.fedoraproject.org/en-US/packaging-guidelines/Scriptlets/

%description
The best open-source remote desktop client software, written in Rust.

%prep
# we have no source, so nothing here

%build
# we have no source, so nothing here

# %global __python %{__python3}

%install

mkdir -p "%{buildroot}/usr/share/remonti" && cp -r ${HBB}/flutter/build/linux/x64/release/bundle/* -t "%{buildroot}/usr/share/remonti"
mkdir -p "%{buildroot}/usr/bin"
install -Dm 644 $HBB/res/rustdesk.service "%{buildroot}/usr/share/remonti/files/remonti.service"
install -Dm 644 $HBB/res/rustdesk.desktop "%{buildroot}/usr/share/remonti/files/remonti.desktop"
install -Dm 644 $HBB/res/rustdesk-link.desktop "%{buildroot}/usr/share/remonti/files/remonti-link.desktop"
install -Dm 644 $HBB/res/128x128@2x.png "%{buildroot}/usr/share/icons/hicolor/256x256/apps/remonti.png"
install -Dm 644 $HBB/res/scalable.svg "%{buildroot}/usr/share/icons/hicolor/scalable/apps/remonti.svg"

%files
/usr/share/remonti/*
/usr/share/remonti/files/remonti.service
/usr/share/icons/hicolor/256x256/apps/remonti.png
/usr/share/icons/hicolor/scalable/apps/remonti.svg
/usr/share/remonti/files/remonti.desktop
/usr/share/remonti/files/remonti-link.desktop

%changelog
# let's skip this for now

%pre
# can do something for centos7
case "$1" in
  1)
    # for install
  ;;
  2)
    # for upgrade
    systemctl stop remonti || true
  ;;
esac

%post
cp /usr/share/remonti/files/remonti.service /etc/systemd/system/remonti.service
cp /usr/share/remonti/files/remonti.desktop /usr/share/applications/
cp /usr/share/remonti/files/remonti-link.desktop /usr/share/applications/
ln -sf /usr/share/remonti/remonti /usr/bin/remonti
systemctl daemon-reload
systemctl enable remonti
systemctl start remonti
update-desktop-database

%preun
case "$1" in
  0)
    # for uninstall
    systemctl stop remonti || true
    systemctl disable remonti || true
    rm /etc/systemd/system/remonti.service || true
  ;;
  1)
    # for upgrade
  ;;
esac

%postun
case "$1" in
  0)
    # for uninstall
    rm /usr/bin/remonti || true
    rmdir /usr/lib/remonti || true
    rmdir /usr/local/remonti || true
    rmdir /usr/share/remonti || true
    rm /usr/share/applications/remonti.desktop || true
    rm /usr/share/applications/remonti-link.desktop || true
    update-desktop-database
  ;;
  1)
    # for upgrade
    rmdir /usr/lib/remonti || true
    rmdir /usr/local/remonti || true
  ;;
esac
