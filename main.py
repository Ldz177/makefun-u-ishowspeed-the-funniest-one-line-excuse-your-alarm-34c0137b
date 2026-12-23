#!/usr/bin/env python3
"""Print the alarm clock's one-line excuse.

The final line is a single 115-byte sentence built around concrete
details -- two clock times (6:58 and the 8:10 bus), a battery level
(3%), and the prop of the clock's last beep -- and it lands its twist
in the closing clause: the beep was saved to confess, not to scream
at someone already late.
"""

# The excuse is exactly 115 bytes in UTF-8, within the 90-165 byte band.
EXCUSE = (
    "At 6:58 my battery hit 3%, so I saved my last beep to confess, "
    "not scream at someone already late for the 8:10 bus."
)


def main() -> None:
    """Print the excuse as a single line."""
    print(EXCUSE)


if __name__ == "__main__":
    main()
