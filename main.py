from flask import Flask, request, render_template
import random

app = Flask(__name__)

# 1. プロジェクトのトップ
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先と結果表示
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # 名前を取得
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # 選んだ手を取得
    hand = request.form.get("hand", None)

    # 接待モードを取得
    is_settai = request.form.get("is_settai")

    # CPUの手をランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モードの場合、CPUは必ず負ける
    if is_settai:
        if hand is None:
            hand = "rock"
        cpu = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock"
        }[hand]

    # じゃんけん処理
    is_win = False

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)