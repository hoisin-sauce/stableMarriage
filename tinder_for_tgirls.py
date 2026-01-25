# femboys & glam gals

class Person:
    def __init__(self, name):
        self.preferences = list()
        self.name = name

    def set_preferences(self, preferences):
        # lower index is better
        self.preferences = preferences

    def __repr__(self):
        return f"{self.name} : {self.preferences}"


class Femboy(Person):
    femboys = list()

    def __init__(self, name):
        super().__init__(name)
        Femboy.femboys.append(self)
        self.flamenco_dances = 0

    def get_next_dance_victim(self) -> 'GlamGal':
        victim = self.preferences[self.flamenco_dances]
        self.flamenco_dances += 1
        return victim


class GlamGal(Person):
    gals = list()

    def __init__(self, name):
        super().__init__(name)
        self.gay = None
        GlamGal.gals.append(self)

    def prefers(self, gay):
        return self.preferences.index(gay) < self.preferences.index(self.gay)

    def is_single(self) -> bool:
        return self.gay is None

    def claims(self, gay):
        self.gay = gay

    def ditches_her_old_gay(self):
        old, self.gay = self.gay, None
        return old

    def spill_the_tea(self):
        return self.name, self.gay.name


def reset_env():
    GlamGal.gals = list()
    Femboy.femboys = list()


def generate_pairings(gals: list[GlamGal], gays: list[Femboy]):
    gays_found = [False] * len(gays)
    gals_gays = [None] * len(gals)
    while not all(gays_found):
        # oh no no femboy
        our_gay = None
        our_gays_place = None

        # we consider the first available gay
        for gays_place, gay in enumerate(gays):
            if gay not in gals_gays:
                # this is our gay
                our_gay = gay
                our_gays_place = gays_place
                break

        # find our gay's next preference
        our_gal = our_gay.get_next_dance_victim()
        our_gals_place = gals.index(our_gal)

        # if gurlboss is single we snatch that man up
        if our_gal.is_single():
            our_gal.claims(our_gay)

            gays_found[our_gays_place] = True
            gals_gays[our_gals_place] = our_gay

        elif our_gal.prefers(our_gay):
            old_gay = our_gal.ditches_her_old_gay()
            old_gays_place = gays.index(old_gay)
            gays_found[old_gays_place] = False

            # get that SCRUB out of here

            our_gal.claims(our_gay)
            gays_found[our_gays_place] = True
            gals_gays[our_gals_place] = our_gay

    teapot = list()
    for gurl in gals:
        teapot.append(gurl.spill_the_tea())

    return teapot

def match_preference_names_with_objects_snake_case_demo(femboys: list[Femboy], glams: list[GlamGal]):
    # this will be an o of n squared (or quad whatever if you really think about it
    # ) algorithm to replace three miliseconds of laziness
    print(femboys)
    print(glams)
    for femboy in femboys:
        for glam in glams:
            femboy.preferences[femboy.preferences.index(glam.name)] = glam

    for gal in glams:
        for femboy in femboys:
            gal.preferences[gal.preferences.index(femboy.name)] = femboy

    # unfuckereid wooooo
