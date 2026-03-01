from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
@app.route('/get_move', methods=['POST'])
def get_move():
    data = request.json
    board = data['board']
    move = find_best_move(board, 'O')
    if move is not None:
        return jsonify({'move': move})
    move = find_best_move(board, 'X')
    if move is not None:
        return jsonify({'move': move})
    if board[4] == '':
        return jsonify({'move': 4})
    for i in range(9):
        if board[i] == '':
            return jsonify({'move': i})
    return jsonify({'move': None})

def find_best_move(board, player):
    wins = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
    for combo in wins:
        vals = [board[combo[0]], board[combo[1]], board[combo[2]]]
        if vals.count(player) == 2 and vals.count('') == 1:
            return combo[vals.index('')]
    return None
if __name__ == '__main__':
    app.run(port=5000)