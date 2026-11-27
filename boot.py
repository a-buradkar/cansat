import storage
import digitalio
import board
from time import sleep

write_en = digitalio.DigitalInOut(board.GP28)
write_en.direction = digitalio.Direction.INPUT
write_en.pull = digitalio.Pull.DOWN

print(write_en.value)
storage.remount("/", readonly = write_en.value)