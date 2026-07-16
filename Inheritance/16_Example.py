# multiple inheritance
class camera:
    def Take_photos(self):
        print("Taking photos")

class music_player:
    def pay_music(self):
        print("playing music")

class mobile(camera, music_player):
    pass

m = mobile()
m.Take_photos()
m.pay_music()