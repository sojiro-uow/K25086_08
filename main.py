from flask import Flask, request, render_template
import random
from datetime import datetime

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

    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)
    is_settai = request.form.get("is_settai")

    cpu = random.choice(["rock", "scissor", "paper"])

    if is_settai:
        if hand is None:
            hand = "rock"
        cpu = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock"
        }[hand]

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


# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 5. 占い結果の計算と表示
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    birthday_str = request.form.get("birthday", "")
    name = request.form.get("name", "").strip()

    rank = 1
    message = "入力不備で占えませんでした"

    try:
        birthday = datetime.strptime(birthday_str, "%Y-%m-%d")
        if not name:
            raise ValueError

        today_str = datetime.now().strftime("%Y%m%d")
        birthday_int = int(birthday.strftime("%Y%m%d"))
        today_int = int(today_str)

        fortune = abs(today_int - birthday_int) * len(name)
        index = fortune % 5

        rank_list = [5, 1, 3, 2, 4]
        rank = rank_list[index]

        messages = {
            5: "最高の一日になります！何事もうまくいくでしょう。",
            4: "良いことがありそうです。積極的に行動しましょう。",
            3: "平穏な一日です。いつも通りのペースを大切に。",
            2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
            1: "今日は無理をせず、ゆっくり休むのが吉です。"
        }

        message = messages[rank]

    except (ValueError, TypeError):
        rank = 1
        message = "入力不備で占えませんでした"

    return render_template('uranai_play.html',
                           name=name,
                           rank=rank,
                           message=message)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)