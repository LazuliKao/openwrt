#
# EN7523 Profile
#

define Device/airoha_en7523-evb
  $(Device/FitImage)
  DEVICE_VENDOR := Airoha
  DEVICE_MODEL := EN7523 Evaluation Board
  DEVICE_DTS := en7523-evb
endef
TARGET_DEVICES += airoha_en7523-evb

define Device/askey_rtf8225vw
  $(Device/Uboot-FitImage)
  DEVICE_VENDOR := Askey
  DEVICE_MODEL := RTF8225VW
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7915-firmware \
                     airoha-en7571-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += askey_rtf8225vw

define Device/fiberhome_sr1041f
  $(Device/FitImage)
  DEVICE_VENDOR := Fiberhome
  DEVICE_MODEL := SR1041F
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += fiberhome_sr1041f

define Device/genexis_arcee
  $(Device/FitImage)
  DEVICE_VENDOR := Heimgard
  DEVICE_MODEL := CX20
  DEVICE_ALT0_VENDOR := Genexis
  DEVICE_ALT0_MODEL := CX20
  DEVICE_ALT1_VENDOR := Genexis
  DEVICE_ALT1_MODEL := Arcee
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += genexis_arcee

define Device/genexis_e650
  $(Device/FitImage)
  DEVICE_VENDOR := Genexis
  DEVICE_MODEL := Aura E650
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7915-firmware \
                     airoha-en7523-kite-npu-firmware \
                     kmod-mdio-gpio kmod-phy-realtek mdio-tools
endef
TARGET_DEVICES += genexis_e650

define Device/genexis_laxy
  $(Device/FitImage)
  DEVICE_VENDOR := Heimgard
  DEVICE_MODEL := Laxy
  DEVICE_ALT0_VENDOR := Genexis
  DEVICE_ALT0_MODEL := Laxy
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += genexis_laxy

define Device/genexis_pixly_r1
  $(Device/Uboot-FitImage)
  DEVICE_VENDOR := Heimgard
  DEVICE_MODEL := CX30
  DEVICE_ALT0_VENDOR := Genexis
  DEVICE_ALT0_MODEL := CX30
  DEVICE_ALT1_VENDOR := Heimgard
  DEVICE_ALT1_MODEL := Pixly R1
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += genexis_pixly_r1

define Device/genexis_rodimus_r1
  $(Device/FitImage)
  DEVICE_VENDOR := Heimgard
  DEVICE_MODEL := HX40
  DEVICE_ALT0_VENDOR := Genexis
  DEVICE_ALT0_MODEL := HX40
  DEVICE_ALT1_VENDOR := Genexis
  DEVICE_ALT1_MODEL := Rodimus R1
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware \
                     kmod-mdio-gpio kmod-phy-realtek
endef
TARGET_DEVICES += genexis_rodimus_r1

define Device/genexis_zephyr
  $(Device/FitImage)
  DEVICE_VENDOR := Heimgard
  DEVICE_MODEL := HX30
  DEVICE_ALT0_VENDOR := Genexis
  DEVICE_ALT0_MODEL := HX30
  DEVICE_ALT1_VENDOR := Genexis
  DEVICE_ALT1_MODEL := Zephyr
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware \
                     kmod-mdio-gpio kmod-phy-realtek
endef
TARGET_DEVICES += genexis_zephyr

define Device/mikrotik_e50ug
  $(Device/RouterBoot)
  DEVICE_MODEL := E50UG (hEX refresh)
  ARTIFACT/uboot-bootloader.bin += | fill-zero 0x100000
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 kmod-usb3
endef
TARGET_DEVICES += mikrotik_e50ug

define Device/mikrotik_e60iugs
  $(Device/RouterBoot)
  DEVICE_MODEL := E60iUGS (hEX S 2025)
  ARTIFACT/uboot-bootloader.bin += | fill-zero 0x100000
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 kmod-usb3 kmod-sfp kmod-pse-gpio
endef
TARGET_DEVICES += mikrotik_e60iugs

define Device/mikrotik_e62iugs-2axd5axt
  $(Device/RouterBoot)
  DEVICE_MODEL := E62iUGS-2axD5axT (hAP ax S)
  ARTIFACT/uboot-bootloader.bin += | fill-zero 0x100000
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 kmod-usb3 kmod-sfp kmod-pse-gpio \
                     kmod-crypto-hw-eip93 kmod-mt7915e kmod-mt7916-firmware
endef
TARGET_DEVICES += mikrotik_e62iugs-2axd5axt

define Device/mitrastar_gpt-2742gx4x5v6
  $(Device/Uboot-FitImage)
  DEVICE_VENDOR := MitraStar
  DEVICE_MODEL := GPT-2742GX4X5v6
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7915-firmware airoha-en7523-kite-npu-firmware \
                     airoha-en7571-firmware
endef
TARGET_DEVICES += mitrastar_gpt-2742gx4x5v6

define Device/raisecom_dr5364
  $(Device/FitImage)
  DEVICE_VENDOR := Raisecom
  DEVICE_MODEL := dr5364
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware \
                     kmod-mdio-gpio kmod-phy-realtek airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += raisecom_dr5364

define Device/raisecom_dr5374
  $(Device/FitImage)
  DEVICE_VENDOR := Raisecom
  DEVICE_MODEL := dr5374
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += raisecom_dr5374

define Device/skyworth_gn630v
  $(Device/FitImage)
  DEVICE_VENDOR := Skyworth
  DEVICE_MODEL := GN630V
  DEVICE_PACKAGES += hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += skyworth_gn630v

define Device/tplink_ex530v-v1
  $(Device/Uboot-FitImage)
  DEVICE_VENDOR := TP-Link
  DEVICE_MODEL := ex530v
  DEVICE_VARIANT := v1
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb3 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7916-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += tplink_ex530v-v1

define Device/tplink_xx230v-v1
  $(Device/Uboot-FitImage)
  DEVICE_VENDOR := TP-Link
  DEVICE_MODEL := xx230v
  DEVICE_VARIANT := v1
  DEVICE_ALT0_VENDOR := TP-Link
  DEVICE_ALT0_MODEL := xx530v
  DEVICE_ALT0_VARIANT := v1
  DEVICE_PACKAGES += kmod-usb-ohci kmod-usb2 \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     kmod-mt7915e kmod-mt7915-firmware kmod-mt7916-firmware \
                     airoha-en7571-firmware airoha-en7523-kite-npu-firmware
endef
TARGET_DEVICES += tplink_xx230v-v1

define Device/h3c_hl202-du-c
  $(Device/FitImage)
  KERNEL := kernel-bin | gzip
  # The generic sysupgrade format is not compatible with the vendor B slot.
  # Emit only the manually installed image until the dedicated upgrade path
  # and its fixed-layout migration have been implemented and verified.
  IMAGES := slotB.bin
  # Leave 80 eraseblocks for rootfs_data, including the UBI bad-block reserve.
  IMAGE/slotB.bin = hl202-check-kernel $$(KDIR)/$$(KERNEL_NAME) | \
    append-kernel | hl202-fit gzip $$(KDIR)/image-$$(DEVICE_DTS).dtb | \
    hl202-hdr2 | hl202-pad | append-rootfs | hl202-pad | check-size 30m | \
    hl202-check-image
  DEVICE_VENDOR := H3C
  DEVICE_MODEL := HL202-DU-C
  DEVICE_DTS := en7523-hl202-du-c
  DEVICE_PACKAGES := kmod-mt7915e kmod-mt7916-firmware \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     luci iperf3 bridger \
                     airoha-en7523-kite-npu-firmware \
                     ethtool \
                     xpon-agent luci-app-xpon
# NB: i2c-tools intentionally not selected: its python3-smbus subpackage
# builds unconditionally via file-scope PYTHON3_PKG_* vars and that path
# was excluded from the verified boot images. libffi (its dependency) is
# shipped again under package/libs; re-enable i2c-tools after verifying
# the python subpackage builds against it.
endef
TARGET_DEVICES += h3c_hl202-du-c

# Requires the open-source U-Boot UBI layout and an HL2-512K factory volume.
define Device/h3c_hl202-du-c-ubi
  $(Device/FitImage)
  DEVICE_VENDOR := H3C
  DEVICE_MODEL := HL202-DU-C
  DEVICE_VARIANT := UBI
  DEVICE_DTS := en7523-hl202-du-c-ubi
  UBINIZE_OPTS := -E 5
  BLOCKSIZE := 128k
  PAGESIZE := 2048
  UBOOTENV_IN_UBI := 1
  KERNEL_IN_UBI := 1
  KERNEL := kernel-bin | gzip
  KERNEL_INITRAMFS := kernel-bin | gzip | \
    fit gzip $$(KDIR)/image-$$(DEVICE_DTS).dtb with-initrd | pad-to 128k
  KERNEL_INITRAMFS_SUFFIX := -recovery.itb
  IMAGES := sysupgrade.itb
  IMAGE/sysupgrade.itb := append-kernel | \
    fit gzip $$(KDIR)/image-$$(DEVICE_DTS).dtb external-static-with-rootfs | \
    append-metadata
  DEVICE_PACKAGES := fitblk uboot-envtools \
                     kmod-mt7915e kmod-mt7916-firmware \
                     hostapd-mbedtls wpa-supplicant-mbedtls \
                     luci iperf3 bridger airoha-en7523-kite-npu-firmware \
                     ethtool xpon-agent luci-app-xpon
endef
TARGET_DEVICES += h3c_hl202-du-c-ubi
