from model.television import Television


class TelevisionManager:
    def __init__(self, television: Television):
        self.television = television

    def power_on(self):
        self.television.power_on()

    def power_off(self):
        self.television.power_off()

    def next_channel(self):
        self.television.next_channel()

    def previous_channel(self):
        self.television.previous_channel()

    def volume_up(self):
        self.television.volume_up()

    def volume_down(self):
        self.television.volume_down()

    def set_channel(self, channel):
        self.television.set_channel(channel)



