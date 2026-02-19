class Television:
    def __init__(self):
        self.__power: bool = False
        self.__volume: int = 0
        self.__channel: int = 1


    def power_on(self):
        self.__power = True

    def power_off(self):
        self.__power = False

    def volume_up(self):
        if self.__power and self.__volume < 10:
            self.__volume += 1

    def volume_down(self):
        if self.__power and self.__volume >= 1:
            self.__volume -= 1

    def next_channel(self):
        if self.__power:
            if self.__channel < 10:
                self.__channel += 1

    def previous_channel(self):
        if self.__power:
            if self.__channel >= 2:
                self.__channel -= 1


    def get_power(self):
        return self.__power


    def get_volume(self):
        return self.__volume

    def get_channel(self):
        if self.__power:
            return self.__channel
        raise Exception('power off, pls power on to perform action')

    def set_channel(self, channel):
        if channel > 10:
            self.__channel = 10
        if channel < 1:
            self.__channel = 1