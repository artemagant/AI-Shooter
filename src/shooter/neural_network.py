import numpy as np
import pyray as pr

from shooter.game import Game


class GameAction:
    def __init__(self, direction, shooting_direction, is_shooting) -> None:
        self.DirectionX = direction.x
        self.DirectionY = direction.y
        self.ShootingDirectionX = shooting_direction.x
        self.ShootingDirectionY = shooting_direction.y
        self.IsShooting = is_shooting


class Layer:
    def __init__(self, AmountOfInputs, AmountOfNeurons) -> None:
        self.weights = 0.1 * np.random.rand(AmountOfInputs, AmountOfNeurons)
        self.biases = np.zeros((1, AmountOfNeurons))

    def Forward(self, inputs):
        self.Output = np.dot(inputs, self.weights) + self.biases

    def Mutated(self, strength=0.03):
        child = Layer(*self.weights.shape)
        child.weights = self.weights + strength * np.random.randn(*self.weights.shape)
        child.biases = self.biases + strength * np.random.randn(*self.biases.shape)
        return child


class ActivationReLU:
    def Forward(self, inputs):
        self.Output = np.maximum(0, inputs)


class ActivationSowtmax:
    def Forward(self, inputs):
        exp_values = np.exp(inputs - np.max(inputs, axis=1, keepdims=True))
        probabilities = exp_values / np.sum(exp_values, axis=1, keepdims=True)
        self.Output = probabilities


class NeuralNetwork:
    def __init__(self, AmountOfInputs) -> None:
        self.Layer1 = Layer(AmountOfInputs, 64)
        self.Layer2 = Layer(64, 32)
        self.Layer3 = Layer(16, 5)
        self.Activation1 = ActivationReLU()
        self.Activation2 = ActivationReLU()
        self.Activation3 = ActivationSowtmax()

    def Forward(self, input):
        self.Layer1.Forward(input)
        self.Activation1.Forward(self.Layer1.Output)
        self.Layer2.Forward(self.Activation1.Output)
        self.Activation2.Forward(self.Layer2.Output)
        self.Layer3.Forward(self.Activation2.Output)
        self.Activation3.Forward(self.Layer3.Output)
        self.Output = [
            self.Activation3.Output[0][0],
            self.Activation3.Output[0][1],
            self.Activation3.Output[0][2],
            self.Activation3.Output[0][3],
            self.Activation3.Output[0][4],
        ]


def Neural(game: Game):
    player_network = NeuralNetwork(len(game.Describe(game.Player)))
    enemy_network = NeuralNetwork(len(game.Describe(game.Enemy)))
    for _ in range(100000):
        if game.Enemy.Dead or game.Player.Dead:
            break
        player_network.Forward(game.Describe(game.Player))
        enemy_network.Forward(game.Describe(game.Enemy))
        player_action = GameAction(
            pr.Vector2(round(player_network.Output[0]), round(player_network.Output[1])),
            pr.Vector2(round(player_network.Output[2]), round(player_network.Output[3])),
            round(player_network.Output[4]),
        )
        enemy_action = GameAction(
            pr.Vector2(round(enemy_network.Output[0]), round(enemy_network.Output[1])),
            pr.Vector2(round(enemy_network.Output[2]), round(enemy_network.Output[3])),
            round(enemy_network.Output[4]),
        )
        game.Frame(player_action, enemy_action)
