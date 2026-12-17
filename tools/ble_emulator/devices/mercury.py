"""Maus-Tec Mercury 1000 (M1K): TS-code text commands over BLE.

Commands are the TS-code lines the EOM sends over the Maus-Link cable,
written to the command characteristic: "T00BV<0-255>" sets the speed,
"S01BV0" is the stop and "S00" the immediate halt. Each write gets a TS-code
reply ("OK" or "FAULT") on the response characteristic. Only the command
service is emulated.
"""

import re

from emulator import DeviceProfile

SERVICE_UUID = "9E509237-9609-4BD8-AEC1-1FABE37EFD39"
TX_UUID = "E4E9BB1A-DBE8-4626-9C9E-EECF2EEBFB16"  # command, EOM -> M1K
RX_UUID = "60F928C0-3610-4816-AF8B-84459E9403BD"  # TS-code reply, notify

_SPEED = re.compile(r"^T0?0B?V(\d+)$")


def _on_command(command: str) -> str:
    command = command.strip().upper()
    match = _SPEED.match(command)
    if match:
        speed = int(match.group(1))
        if speed > 255:
            print(f"[m1k] bad speed {speed}")
            return "FAULT"
        print(f"[m1k] speed {speed}")
        return "OK"
    if command.startswith(("S01", "S1")):
        print("[m1k] stop")
        return "OK"
    if command.startswith(("S00", "S0")):
        print("[m1k] halt")
        return "OK"
    print(f"[m1k] unknown command {command!r}")
    return "FAULT"


PROFILE = DeviceProfile(
    name="Mercury Control",
    service_uuid=SERVICE_UUID,
    tx_uuid=TX_UUID,
    rx_uuid=RX_UUID,
    on_command=_on_command,
)
