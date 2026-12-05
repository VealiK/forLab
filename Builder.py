class Building:
    def __init__(self):
        self.cnt_living_room = None
        self.cnt_rest_room = None
        self.cnt_floor = None
        self.cnt_kitchen = None
        self.ceiling_height = None

    def show(self):
        print("Параметры строения:")
        print("Кол-во комнат:", self.cnt_living_room)
        print("Кол-во туалетов:", self.cnt_rest_room)
        print("Кол-во этажей:", self.cnt_floor)
        print("Кол-во кухонь:", self.cnt_kitchen)
        print("Высота потолков:", self.ceiling_height)


class BuildingBuilder:
    def __init__(self):
        self.building = Building()

    def set_cnt_living_room(self, cnt_living_room):
        self.building.cnt_living_room = cnt_living_room
        return self

    def set_cnt_rest_room(self, cnt_rest_room):
        self.building.cnt_rest_room = cnt_rest_room
        return self

    def set_cnt_floor(self, cnt_floor):
        self.building.cnt_floor = cnt_floor
        return self

    def set_cnt_kitchen(self, cnt_kitchen):
        self.building.cnt_kitchen = cnt_kitchen
        return self

    def set_ceiling_height(self, ceiling_height):
        self.building.ceiling_height = ceiling_height
        return self

    def build(self):
        return self.building


class BuildingDirector:
    def __init__(self, builder):
        self.builder = builder

    def build_house(self):
        return (
            self.builder
            .set_cnt_living_room(5)
            .set_cnt_rest_room(2)
            .set_cnt_floor(2)
            .set_cnt_kitchen(1)
            .set_ceiling_height(3)
            .build()
        )

    def build_office(self):
        return (
            self.builder
            .set_cnt_living_room(0)
            .set_cnt_rest_room(4)
            .set_cnt_floor(5)
            .set_cnt_kitchen(1)
            .set_ceiling_height(3.5)
            .build()
        )