class Hero:

    __jumlah = 0

    def __init__(self, nama, health, attPower, armor):
        self.__name = nama
        self.__healthStandar = health
        self.__attPowerStandar = attPower
        self.__armorStandar = armor

        self.__level = 1
        self.__exp = 0

        self.__healthMax = health * self.__level
        self.__attPower = attPower * self.__level
        self.__armor = armor * self.__level

        self.__health = self.__healthMax

        Hero.__jumlah += 1

    @property
    def gainEXP(self):
        pass

    @gainEXP.setter
    def gainEXP(self, addEXP):
        self.__exp += addEXP

        while self.__exp >= 100:
            print(self.__name, "level up")

            self.__level += 1
            self.__exp -= 100

            self.__healthMax = self.__healthStandar * self.__level
            self.__attPower = self.__attPowerStandar * self.__level
            self.__armor = self.__armorStandar * self.__level

            self.__health = self.__healthMax

    def attack(self, musuh):
        self.gainEXP = 50

    @property
    def info(self):
        return self.__name + " level " + str(self.__level) + ": \n" + \
               "\thealth = " + str(self.__health) + "/" + str(self.__healthMax) + "\n" + \
               "\tattack = " + str(self.__attPower) + "\n" + \
               "\tarmor = " + str(self.__armor) + "\n"


# Test Case
slardar = Hero('slardar', 100, 8, 12)
axe = Hero('axe', 100, 8, 13)

print(slardar.info)

slardar.attack(axe)
slardar.attack(axe)
slardar.attack(axe)

print(slardar.info)