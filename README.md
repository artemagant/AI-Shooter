# AI's shooter

###  Main
---
#### Play shooter game vs neural network
> [!NOTE]
> screenshot of game
---
#### How to run
```bash
uv run main
```
##### Tests
```bash
uv run tests
```
---
### Plans
- [ ] Main game
    - [x] ~~Player Movement~~
    - [x] ~~Collisions~~
        - [x] ~~With walls~~
        - [x] ~~With map~~
    - [x] ~~Shooting~~
    - [x] Map loading form files
    - [ ] Main menu
       - Settings and other thingis
- [ ] Neural network
    - [Like in my AI-Pong](https://github.com/artemagant/Ai-for-Pong)
    - I would have ~100 inputs for network, so i think about 100->128->64->5 or maybe different number of outputs. Idk
    - [ ] So, creating Layer class
    - [ ] ReLU activation
    - [ ] Saving and loading weights and biases
- [ ] Training Loop
    - [ ] Create different types of scripted enemys for model's learning
        > [!NOTE]
        > Think of different types of enemys and theirs behavior
    - [ ] Train it

