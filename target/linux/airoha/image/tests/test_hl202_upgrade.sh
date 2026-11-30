#!/bin/sh
# SPDX-License-Identifier: GPL-2.0-only

set -eu
here="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
. "$here/../../en7523/base-files/lib/upgrade/platform.sh"

board_name() { printf '%s\n' "$board"; }
sync() { :; }
nand_do_upgrade() { [ "$1" = other-image ]; }

board=h3c,hl202-du-c
status=0
platform_check_image image || status=$?
[ "$status" -eq 74 ] || exit 1

status=0
( platform_do_upgrade image ) || status=$?
[ "$status" -eq 1 ] || exit 1

board=example,other
platform_check_image other-image
platform_do_upgrade other-image
