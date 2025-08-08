def main():
    # 迷路のデータ（■が壁、□が通路、Sがスタート、Gがゴール、Pがプレイヤーの初期位置）
    maze_data = [
    "■■■■■■■■■■■■■■■■■■G■",
    "■□□□■□□□□□□□■□□□□□□■",
    "■□■□■□■■■■■□■□■■■□■■",
    "■□■□■□■□□□■□■□■□□□■■",
    "■□■□■□■□■□■□■□■□■■■■",
    "■□■□□□■□■□■□□□■□□□■■",
    "■□■■■■■□■□■■■■■■□■■■",
    "■□□□□□□□■□□□□□□□□□■■",
    "■■■■■■■□■■■■■■■■■□■■",
    "■□□□□□■□□□□□□□□□■□■■",
    "■□■■■□■■■■■■■■■□■□■■",
    "■□■□□□■□□□□□□□■□■□■■",
    "■□■□■■■□■■■■■□■□■□■■",
    "■□■□□□□□■□□□■□■□■□■■",
    "■□■■■■■■■□■□■□■□■□■■",
    "■□□□□□□□□□■□■□□□■□■■",
    "■■■■■■■■■■■□■■■■■□■■",
    "■□□□□□□□□□□□□□□□□□■■",
    "■□□■□■■■■■■■■■■■■■■■",
    "■S■■■■■■■■■■■■■■■■■■"
    ]

    # 迷路の寸法を取得
    height = len(maze_data)
    width = len(maze_data[0])
    
    # 壁の高さ
    wall_height = 3
    
    # ブロックの幅（各セルは2ブロック幅）
    block_width = 2
    
    # 迷路を構築
    for y in range(height):
        for x in range(width):
            cell = maze_data[y][x]
            
            # 現在のセルの左上の座標を計算
            base_x = (x * block_width) - (width * block_width) // 2
            base_z = (y * block_width) - (height * block_width) // 2
            base_y = 0
            
            if cell == "■":  # 壁
                # 2x2ブロックの壁を建てる
                for dx in range(block_width):
                    for dz in range(block_width):
                        for dy in range(wall_height):
                            blocks.place(GRASS, pos(base_x + dx, base_y + dy, base_z + dz))
            
            elif cell == "S":  # スタート地点
                # 床を設置（スタート地点を目立たせるために別のブロックを使用可能）
                for dx in range(block_width):
                    for dz in range(block_width):
                        blocks.place(GOLD_BLOCK, pos(base_x + dx, base_y, base_z + dz))
            
            elif cell == "G":  # ゴール地点
                # 床を設置（ゴール地点を目立たせるために別のブロックを使用）
                for dx in range(block_width):
                    for dz in range(block_width):
                        blocks.place(DIAMOND_BLOCK, pos(base_x + dx, base_y, base_z + dz))
            
            elif cell == "□":  # 通路
                # 床を設置
                for dx in range(block_width):
                    for dz in range(block_width):
                        blocks.place(PLANKS_OAK, pos(base_x + dx, base_y, base_z + dz))

def on_on_chat():
    main()
player.on_chat("maze", on_on_chat)
