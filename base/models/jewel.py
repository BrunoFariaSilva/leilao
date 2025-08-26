
class Jewel:
    def __init__(self, name: str, winning_bid_index: int):
        self.name = name.title()
        self.winning_bid_index = winning_bid_index

    def convert_jewel_to_dict(self):
        return {"winning bid index": self.winning_bid_index,
                "name": self.name}