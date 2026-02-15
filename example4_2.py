#画像サイズの定義
width = 9
height = 9

#画像用配列を生成
img = [[0 for i in range(width)] for j in range(height)]

#ファイル名を指定
filename = 'output.pgm'

#ファイルを書き込みモードで開く
with open(filename, "w")as fout:

    for j in range(height):
        for i in range(width):
            img[j][i] = 255-(abs(255-(j*32+i*32)))

    fout.write("P2\n")
    fout.write(f"{width} {height}\n")
    fout.write("255\n")

    for j in range(height):
        for i in range(width):
            fout.write(f"{img[j][i]} ")
        fout.write("\n")

print(f"ファイル'{filename}'を作製しました")

