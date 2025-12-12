cards.py
- Class and functions to keep track of the cards and suits

rules.py
- Functions that contain some of the rules of the game

strategy.py
- Classes containing strategy logic. Initial SimpleStrategy is really basic logic that lets the game progress, but more complex logic can be added later

game.py
- Code to play a game of euchre
- Has functions that go through all steps of the game
- Incomplete as of now

test.py
- Has some tests, but not super built out

TODO:
- Add going alone
- Fix the second round of trump choosing: Currently first round seems correct but then it forces dealer to just pick one, instead of giving the rest a chance. Also doesn't prevent choosing the turned down suit
- Add more complex strategy. Could be manually specified logic, and then can move on to more complex machine learning (reinforcement learning?) model
- Create simulation.py, which will run many games or can just focus on one hand at a time
