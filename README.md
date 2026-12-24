# Xbox controller drivers

Common files (firmware, module aliases, blacklist and udev rules) for the three kernel drivers that together cover all Xbox controllers. They replace the in-kernel `xpad` driver, which is blacklisted. Installing any of them also installs the other two.

| Controller                 | USB cable    | Wireless adapter                 | Bluetooth |
|----------------------------|--------------|----------------------------------|-----------|
| Xbox One, Xbox Series X\|S | `xone`       | `xone` (Xbox Wireless Adapter)   | `xpadneo` |
| Xbox 360                   | `xpad-noone` | `xpad-noone` (Xbox 360 receiver) | -         |
| Original Xbox              | `xpad-noone` | -                                | -         |

The driver is selected by the way the controller is connected, so the same Xbox One or Series controller uses `xone` or `xpadneo` depending on the connection.

## xone

Xbox One and Xbox Series X|S controllers and accessories, through the USB cable or the Xbox Wireless Adapter (dongle).

- Audio: the headset jack on the controller works as a sound card, for both playback and microphone. Xbox wireless headsets are supported through the dongle.
- Chatpad, Rock Band 4 guitars and drums.
- Rumble, battery level, control of the Xbox button LED.
- Share button and Elite paddles.

Third party racing wheels are not supported. The firmware for the dongle is included in this package.

Project: https://github.com/dlundqvist/xone

## xpadneo

Xbox One and Xbox Series X|S controllers through Bluetooth, plus some compatible controllers (8BitDo, GameSir).

- Rumble, including the triggers, with adjustable intensity.
- Battery level.
- Share button, Elite Series 2 paddles and profiles.
- Mouse mode, toggled with Xbox button + View.

There is no audio: the controllers do not support it through Bluetooth. Use the cable or the dongle for the headset jack.

Project: https://github.com/atar-axis/xpadneo

## xpad-noone

Original Xbox and Xbox 360 controllers, including the wireless Xbox 360 ones and third party controllers that present themselves as Xbox 360 controllers. It is the in-kernel `xpad` driver with the Xbox One support disabled, so it does not conflict with `xone`.

- Rumble and control of the player LEDs.
- Wireless Xbox 360 controllers can be turned off by holding the Xbox button.

There is no audio support.

Project: https://github.com/forkymcforkface/xpad-noone

## Packages

The drivers are available in three flavors, do not mix them:

- `dkms-xone`, `dkms-xpadneo`, `dkms-xpad-noone`: built through DKMS.
- `akmod-xone`, `akmod-xpadneo`, `akmod-xpad-noone`: built through akmods.
- `kmod-xone`, `kmod-xpadneo`, `kmod-xpad-noone`: prebuilt modules, only for Enterprise Linux 10.
