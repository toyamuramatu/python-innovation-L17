import pyxel

# 画面サイズ
W = 160
H = 120

# プレイヤー1（下・赤）の位置と大きさ
pad_x = 70
pad_y = 105
pad_w = 20
pad_h = 5

# プレイヤー2（上・青）の位置と大きさ
pad2_x = 70
pad2_y = 10
pad2_w = 20
pad2_h = 5

# ボールの位置と速さ
ball_x = 78
ball_y = 58
vx = 1
vy = 1

# 待機タイマーと得点
wait_timer = 0
score1 = 0  # 下プレイヤーの得点
score2 = 0  # 上プレイヤーの得点

def update():
    global pad_x, pad2_x, ball_x, ball_y, vx, vy, wait_timer, score1, score2

    # --- パドルの操作 ---
    if pad_x > 0:
        if pyxel.btn(pyxel.KEY_LEFT):
            pad_x -= 2
    if pad_x + pad_w < W:
        if pyxel.btn(pyxel.KEY_RIGHT):
            pad_x += 2

    # --- パドル2の操作 ---
    if pad2_x > 0:
        if pyxel.btn(pyxel.KEY_A):
            pad2_x -= 2
    if pad2_x + pad2_w < W:
        if pyxel.btn(pyxel.KEY_D):
            pad2_x += 2

    # --- 待機タイマーが作動中ならカウントダウンして処理をスキップ ---
    if wait_timer > 0:
        wait_timer -= 1
        return

    # --- ボールの移動 ---
    ball_x += vx
    ball_y += vy

    # --- 壁との反射 ---
    if ball_x < 0 or ball_x > W - 3:
        vx = -vx

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        vy = -vy

    # --- パドル2との当たり判定 ---   
    if ((pad2_x <= ball_x and ball_x <= pad2_x + pad2_w) and
        (pad2_y + pad2_h <= ball_y and ball_y <= pad2_y + pad2_h)):
        vy = -vy

    # --- 下に落ちたらリセット（上プレイヤーに得点） ---
    if ball_y > H:
        score2 += 1
        pad_x = 70
        pad2_x = 70
        ball_x = 78
        ball_y = 58
        vx = 1
        vy = -1
        wait_timer = 90

    # --- 上に抜けたらリセット（下プレイヤーに得点） ---
    if ball_y <= 0:
        score1 += 1
        pad_x = 70
        pad2_x = 70
        ball_x = 78
        ball_y = 58
        vx = 1
        vy = 1
        wait_timer = 90


def draw():
    pyxel.cls(0)

    # スコア表示（左上にそれぞれの得点を色分けして表示）
    pyxel.text(5, 5, f"P2: {score2}", 5)  # 青色（パドル2と同じ色）
    pyxel.text(5, 110, f"P1: {score1}", 8)  # 赤色（パドル1と同じ色）

    # パドル
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, 8)
    pyxel.rect(pad2_x, pad2_y, pad2_w, pad2_h, 5)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, 7)

    # 待機中のカウントダウン表示
    if wait_timer > 0:
        sec = (wait_timer - 1) // 30 + 1
        pyxel.text(78, 45, str(sec), 10)

pyxel.init(W, H, title="PONG Sample")
pyxel.run(update, draw)