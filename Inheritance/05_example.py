class phone:
    def call(self):
        print("calling...")

class smartphone(phone):
    def browse(self):
        print("internet browseing")


s = smartphone()
s.call()
s.browse()