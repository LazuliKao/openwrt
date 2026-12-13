#
# xPON subsystem / OMCI agent / Airoha GPON MAC as loadable modules.
#
# 目的：调试数据面时只需重编这几个 .ko，直接 scp 到设备 insmod，
# 不必重编内核与全部 kmod，也不必重刷整机镜像。
#
include $(TOPDIR)/rules.mk
include $(INCLUDE_DIR)/kernel.mk

PKG_NAME:=airoha-xpon
PKG_RELEASE:=1

include $(INCLUDE_DIR)/package.mk

define KernelPackage/xpon
  SUBMENU:=Network Devices
  TITLE:=Generic xPON subsystem
  KCONFIG:=CONFIG_XPON
  FILES:=$(LINUX_DIR)/net/xpon/xpon.ko
  AUTOLOAD:=$(call AutoLoad,19,xpon)
endef

define KernelPackage/xpon/description
 Generic Passive Optical Network subsystem (registration, optical state, sysfs).
endef

define KernelPackage/xpon-omci
  SUBMENU:=Network Devices
  TITLE:=xPON OMCI agent
  DEPENDS:=+kmod-xpon
  KCONFIG:=CONFIG_XPON_OMCI
  FILES:=$(LINUX_DIR)/net/xpon/omci/omci.ko
  AUTOLOAD:=$(call AutoLoad,20,omci)
endef

define KernelPackage/xpon-omci/description
 In-kernel OMCI agent used by GPON and XGS-PON devices.
endef

define KernelPackage/airoha-xpon
  SUBMENU:=Network Devices
  TITLE:=Airoha/EcoNet xPON MAC driver
  DEPENDS:=+kmod-xpon +kmod-xpon-omci
  KCONFIG:=CONFIG_AIROHA_XPON_V1
  FILES:=$(LINUX_DIR)/drivers/net/ethernet/airoha/airoha-xpon.ko
  AUTOLOAD:=$(call AutoLoad,21,airoha-xpon)
endef

define KernelPackage/airoha-xpon/description
 Airoha/EcoNet GPON and EPON MAC driver with GDM2 data path.
endef

$(eval $(call KernelPackage,xpon))
$(eval $(call KernelPackage,xpon-omci))
$(eval $(call KernelPackage,airoha-xpon))

define KernelPackage/xpon-oam
  SUBMENU:=Network Devices
  TITLE:=xPON OAM support
  DEPENDS:=+kmod-xpon
  KCONFIG:=CONFIG_XPON_OAM
  FILES:=$(LINUX_DIR)/net/xpon/xpon-oam.ko
  AUTOLOAD:=$(call AutoLoad,20,xpon-oam)
endef

define KernelPackage/xpon-oam/description
 xPON OAM support for EPON and CTC management.
endef

$(eval $(call KernelPackage,xpon-oam))
