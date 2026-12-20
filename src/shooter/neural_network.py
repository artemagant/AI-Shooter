from os import error

import numpy as np
import pyray as pr
from tqdm import tqdm

from shooter.game import Game
from shooter.player_like import PlayerLike


class GameAction:
    def __init__(self, direction, shooting_direction, is_shooting) -> None:
        self.DirectionX = direction.x
        self.DirectionY = direction.y
        self.ShootingDirectionX = shooting_direction.x
        self.ShootingDirectionY = shooting_direction.y
        self.IsShooting = is_shooting


class Layer:
    def __init__(self, AmountOfInputs, AmountOfNeurons) -> None:
        self.Weights = 0.1 * np.random.rand(AmountOfInputs, AmountOfNeurons)
        self.Biases = np.zeros((1, AmountOfNeurons))

    def Forward(self, inputs):
        self.Output = np.dot(inputs, self.Weights) + self.Biases

    def Mutated(self, strength=0.03):
        child = Layer(*self.Weights.shape)
        child.Weights = self.Weights + strength * np.random.randn(*self.Weights.shape)
        child.Biases = self.Biases + strength * np.random.randn(*self.Biases.shape)
        return child


class ActivationReLU:
    def Forward(self, inputs):
        self.Output = np.maximum(0, inputs)


class ActivationSowtmax:
    def Forward(self, inputs):
        exp_values = np.exp(inputs - np.max(inputs, axis=1, keepdims=True))
        probabilities = exp_values / np.sum(exp_values, axis=1, keepdims=True)
        self.Output = probabilities


class Save:
    def __init__(self, path="Models/model.npz") -> None:
        self.Path = path
        self.BestScore = 0
        self.Layers = []

    def Save(self) -> None:
        np.savez(
            self.Path,
            w1=self.Layers[0].Weights,
            b1=self.Layers[0].Biases,
            w2=self.Layers[1].Weights,
            b2=self.Layers[1].Biases,
            w3=self.Layers[2].Weights,
            b3=self.Layers[2].Biases,
            best=self.BestScore,
        )

    def Load(self):
        data = np.load(self.Path, allow_pickle=True)
        layer1 = Layer(*data["w1"].shape)
        layer2 = Layer(*data["w2"].shape)
        layer3 = Layer(*data["w3"].shape)
        layer1.Weights = data["w1"]
        layer1.Biases = data["b1"]
        layer2.Weights = data["w2"]
        layer2.Biases = data["b2"]
        layer3.Weights = data["w3"]
        layer3.Biases = data["b3"]
        self.Layers = [layer1, layer2, layer3]
        self.BestScore = data["best"]


class NeuralNetwork:
    def __init__(self, AmountOfInputs, path="Models/model.npz") -> None:
        self.Layer1 = Layer(AmountOfInputs, 32)
        self.Layer2 = Layer(32, 16)
        self.Layer3 = Layer(16, 5)
        self.Activation1 = ActivationReLU()
        self.Activation2 = ActivationReLU()
        self.Activation3 = ActivationSowtmax()
        self.Path = path
        self.Save = Save(path)

    def Mutate(self, strength=0.03):
        self.Layer1 = self.Layer1.Mutated(strength)
        self.Layer2 = self.Layer2.Mutated(strength)
        self.Layer3 = self.Layer3.Mutated(strength)

    def Forward(self, input):
        self.Layer1.Forward(input)
        self.Activation1.Forward(self.Layer1.Output)
        self.Layer2.Forward(self.Activation1.Output)
        self.Activation2.Forward(self.Layer2.Output)
        self.Layer3.Forward(self.Activation2.Output)
        self.Activation3.Forward(self.Layer3.Output)
        output = self.Layer3.Output[0]
        self.Output = [
            float(np.tanh(output[0])),
            float(np.tanh(output[1])),
            float(np.tanh(output[2])),
            float(np.tanh(output[3])),
            float(1 / (1 + np.exp(-output[4]))),
        ]

    def SaveModel(self):
        self.Save.Save()

    def LoadModel(self):
        # See, if model under save_path is exists and is valid
        try:
            self.Save.Load()
            self.Layer1 = self.Save.Layers[0]
            self.Layer2 = self.Save.Layers[1]
            self.Layer3 = self.Save.Layers[2]
        # If not, give an error and create default model
        except error as e:
            self.Save.Layers = [self.Layer1, self.Layer2, self.Layer3]


def GetDirection(value):
    if value < -0.33:
        return -1
    if value > 0.33:
        return 1
    return 1


def Neural(game: Game):
    player_rect = pr.Rectangle(game.Map.PlayerSpawnPoint.x, game.Map.PlayerSpawnPoint.y, 25, 25)
    player: PlayerLike = PlayerLike(
        rect=pr.Rectangle(player_rect.x, player_rect.y, player_rect.width, player_rect.height),
        speed=5,
        color=pr.WHITE,
        name="Player",
        shooting_cooldown=0.2,
        max_hp=100,
        damage=5,
        bullet_size=pr.Vector2(7, 7),
        bullet_color=pr.LIGHTGRAY,
        bullet_speed=10,
    )

    enemy = PlayerLike(
        rect=pr.Rectangle(game.Map.EnemySpawnPoint.x, game.Map.EnemySpawnPoint.y, 25, 25), name="Enemy", color=pr.GRAY
    )
    print(f"Loading {'Models/model.npz'}")
    player_network = NeuralNetwork(len(game.Describe(game.Player)))
    player_network.LoadModel()
    enemy_network = NeuralNetwork(len(game.Describe(game.Enemy)))
    enemy_network.LoadModel()
    for _ in tqdm(range(1000)):
        player_network.Mutate()
        for _ in range(100):
            if game.Enemy.Dead or game.Player.Dead:
                break
            player_network.Forward(game.Describe(game.Player))
            enemy_network.Forward(game.Describe(game.Enemy))
            player_action = GameAction(
                pr.Vector2(GetDirection(player_network.Output[0]), GetDirection(player_network.Output[1])),
                pr.Vector2(GetDirection(player_network.Output[2]), GetDirection(player_network.Output[3])),
                player_network.Output[4],
            )
            enemy_action = GameAction(
                pr.Vector2(GetDirection(enemy_network.Output[0]), GetDirection(enemy_network.Output[1])),
                pr.Vector2(GetDirection(enemy_network.Output[2]), GetDirection(enemy_network.Output[3])),
                enemy_network.Output[4],
            )
            game.Frame(player_action, enemy_action)
        if game.Score > player_network.Save.BestScore:
            player_network.SaveModel()
            enemy_network.LoadModel()
            print(f"\nFound new weights with score {game.Score}")
        else:
            player_network.LoadModel()
        game.Update(game.Map, game.Walls, player.Copy(), enemy.Copy())
