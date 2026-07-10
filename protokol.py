import struct

class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def serializuj(self):
        # Pakowanie do formatu binarnego
        return struct.pack("ii", self.x, self.y)

    @staticmethod
    def deserializuj(dane):
        # Rozpakowywanie z formatu binarnego
        rozpakowane = struct.unpack("ii", dane)
        return Punkt(*rozpakowane)