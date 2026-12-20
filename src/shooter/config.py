import json


class Config:
    def LoadData(self, path="./src/config.json"):
        data = None
        try:
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
        except OSError:
            pass
        if not data:
            data = {
                "debugging": False,
                "map": "./Maps/map.json",
                "mode": "player_mirror",
                "model_path": "./Models/model.npz",
            }
        return data

    def SaveData(
        self,
        path="./src/config.json",
        debugging: bool = False,
        map_path="./Maps/map.json",
        mode="player_mirror",
        model_path="./Models/model.npz",
    ):
        with open(path, encoding="utf-8", mode="w") as file:
            json.dump({"debugging": debugging, "map": map_path, "mode": mode, "model_path": model_path}, file)
