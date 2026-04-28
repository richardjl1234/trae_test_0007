#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试儿童数字华容道游戏核心逻辑
"""

import random
import time

class HuaRongDaoLogic:
    def __init__(self):
        self.board_size = 4
        self.board = []
        self.empty_pos = (3, 3)
        self.moves = 0
        self.is_playing = False
        self.start_time = None
        
    def init_board(self):
        """初始化棋盘"""
        self.board = []
        num = 1
        for i in range(self.board_size):
            row = []
            for j in range(self.board_size):
                if i == self.board_size - 1 and j == self.board_size - 1:
                    row.append(0)
                else:
                    row.append(num)
                    num += 1
            self.board.append(row)
        self.empty_pos = (self.board_size - 1, self.board_size - 1)
        self.moves = 0
        self.is_playing = False
        self.start_time = None
        
    def print_board(self):
        """打印棋盘"""
        print("\n当前棋盘状态:")
        for row in self.board:
            row_str = []
            for num in row:
                if num == 0:
                    row_str.append("  ")
                else:
                    row_str.append(f"{num:2}")
            print(" | ".join(row_str))
            print("-" * 25)
        print(f"步数: {self.moves}")
        
    def is_adjacent(self, pos1, pos2):
        """检查两个位置是否相邻"""
        x1, y1 = pos1
        x2, y2 = pos2
        return (abs(x1 - x2) == 1 and y1 == y2) or (abs(y1 - y2) == 1 and x1 == x2)
        
    def move_tile(self, x, y):
        """移动数字块"""
        if not self.is_playing:
            self.is_playing = True
            self.start_time = time.time()
            
        if self.is_adjacent((x, y), self.empty_pos):
            ex, ey = self.empty_pos
            self.board[x][y], self.board[ex][ey] = self.board[ex][ey], self.board[x][y]
            self.empty_pos = (x, y)
            self.moves += 1
            return True
        return False
        
    def check_win(self):
        """检查是否获胜"""
        expected = 1
        for i in range(self.board_size):
            for j in range(self.board_size):
                if i == self.board_size - 1 and j == self.board_size - 1:
                    if self.board[i][j] != 0:
                        return False
                else:
                    if self.board[i][j] != expected:
                        return False
                    expected += 1
        return True
        
    def shuffle_board(self):
        """打乱棋盘"""
        moves_count = 100
        for _ in range(moves_count):
            adjacent_positions = []
            ex, ey = self.empty_pos
            
            if ex > 0:
                adjacent_positions.append((ex - 1, ey))
            if ex < self.board_size - 1:
                adjacent_positions.append((ex + 1, ey))
            if ey > 0:
                adjacent_positions.append((ex, ey - 1))
            if ey < self.board_size - 1:
                adjacent_positions.append((ex, ey + 1))
                
            if adjacent_positions:
                x, y = random.choice(adjacent_positions)
                self.board[x][y], self.board[ex][ey] = self.board[ex][ey], self.board[x][y]
                self.empty_pos = (x, y)
                
        self.moves = 0
        self.is_playing = False
        self.start_time = None

def test_game_logic():
    """测试游戏核心逻辑"""
    print("=" * 50)
    print("儿童数字华容道游戏核心逻辑测试")
    print("=" * 50)
    
    # 创建游戏实例
    game = HuaRongDaoLogic()
    
    # 测试1: 初始化棋盘
    print("\n测试1: 初始化棋盘")
    game.init_board()
    game.print_board()
    assert game.check_win(), "初始状态应该是获胜状态"
    print("✓ 初始化棋盘测试通过")
    
    # 测试2: 移动数字块
    print("\n测试2: 移动数字块")
    game.init_board()
    # 尝试移动15（在(3,2)位置）
    assert game.move_tile(3, 2), "应该可以移动15"
    game.print_board()
    assert game.board[3][3] == 15, "15应该移动到空白格位置"
    assert game.board[3][2] == 0, "原15位置应该是空白格"
    assert game.moves == 1, "步数应该是1"
    print("✓ 移动数字块测试通过")
    
    # 测试3: 打乱棋盘
    print("\n测试3: 打乱棋盘")
    game.init_board()
    game.shuffle_board()
    game.print_board()
    assert not game.check_win(), "打乱后不应该是获胜状态"
    print("✓ 打乱棋盘测试通过")
    
    # 测试4: 获胜条件
    print("\n测试4: 获胜条件")
    game.init_board()
    # 移动12（位置2,3）到空白格位置(3,3)，然后移回来
    game.move_tile(2, 3)  # 移动12到空白格
    game.move_tile(3, 3)  # 移动12回到原位置
    game.print_board()
    assert game.check_win(), "应该回到获胜状态"
    print("✓ 获胜条件测试通过")
    
    print("\n" + "=" * 50)
    print("所有核心逻辑测试通过！")
    print("=" * 50)
    
    # 演示游戏玩法
    print("\n\n游戏玩法演示:")
    print("-" * 50)
    game.init_board()
    game.shuffle_board()
    print("打乱后的棋盘:")
    game.print_board()
    
    print("\n提示: 点击与空白格相邻的数字可以移动它们")
    print("目标: 将数字按1-15顺序排列，空白格在右下角")

if __name__ == "__main__":
    test_game_logic()
