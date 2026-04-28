#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
儿童数字华容道游戏
4×4 基础棋盘，简约可爱界面
支持打乱重置、步数记录、通关提示
操作顺滑，专为儿童逻辑训练设计
"""

import tkinter as tk
from tkinter import messagebox, font
import random
import time
import platform

def get_chinese_font():
    """获取系统中可用的中文字体"""
    # 扩展的中文字体候选列表，包含英文名和中文名
    font_candidates = [
        # Windows字体
        "Microsoft YaHei",      # 微软雅黑
        "微软雅黑",
        "SimHei",                # 黑体
        "黑体",
        "KaiTi",                 # 楷体
        "楷体",
        "FangSong",              # 仿宋
        "仿宋",
        "NSimSun",               # 新宋体
        "新宋体",
        "SimSun",                # 宋体
        "宋体",
        
        # macOS字体
        "PingFang SC",           # 苹方
        "Hiragino Sans GB",      # 冬青黑体
        "STHeiti",               # 华文黑体
        "Arial Unicode MS",
        "Heiti SC",              # 黑体-简
        
        # Linux字体
        "WenQuanYi Zen Hei",     # 文泉驿正黑
        "文泉驿正黑",
        "WenQuanYi Micro Hei",   # 文泉驿微米黑
        "文泉驿微米黑",
        "Noto Sans CJK SC",      # Google Noto
        "Noto Sans SC",
        "AR PL UKai CN",         # 文鼎PL中楷
        "AR PL UMing CN",        # 文鼎PL细上海宋
        "Droid Sans Fallback",   # Android默认字体
        "DejaVu Sans",           # 通用字体
        
        # 通用备选
        "sans-serif",
        "serif",
        "monospace",
    ]
    
    # 获取系统可用字体
    available_fonts = font.families()
    
    # 尝试选择合适的中文字体
    for font_name in font_candidates:
        if font_name in available_fonts:
            return font_name
    
    # 如果没有找到，返回默认字体
    return "TkDefaultFont"

class HuaRongDaoGame:
    def __init__(self, root):
        self.root = root
        self.root.title("儿童数字华容道")
        self.root.geometry("500x650")
        self.root.resizable(True, True)
        
        # 获取可用的中文字体
        self.chinese_font = get_chinese_font()
        
        # 字体配置 - 使用支持中文的字体
        self.fonts = {
            'title': (self.chinese_font, 22, "bold"),
            'info': (self.chinese_font, 14),
            'button': (self.chinese_font, 12, "bold"),
            'tile': (self.chinese_font, 20, "bold"),
            'hint': (self.chinese_font, 10)
        }
        
        # 游戏状态
        self.board_size = 4
        self.board = []
        self.empty_pos = (3, 3)  # 初始空白格位置
        self.moves = 0
        self.is_playing = False
        self.start_time = None
        
        # 颜色配置（简约可爱风格）
        self.colors = {
            'bg': '#FFF5E6',
            'board_bg': '#FFE4C4',
            'tile_bg': '#FF9999',
            'tile_fg': '#FFFFFF',
            'tile_hover': '#FFB3B3',
            'empty_bg': '#FFE4C4',
            'btn_bg': '#99CCFF',
            'btn_fg': '#FFFFFF',
            'btn_hover': '#B3D9FF',
            'text_fg': '#666666'
        }
        
        # 初始化界面
        self.setup_ui()
        self.init_board()
        self.update_board_display()
        
    def setup_ui(self):
        """设置用户界面"""
        # 主框架
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 标题
        self.title_label = tk.Label(
            self.main_frame, 
            text="数字华容道", 
            font=self.fonts['title'], 
            bg=self.colors['bg'],
            fg=self.colors['text_fg']
        )
        self.title_label.pack(pady=10)
        
        # 信息显示区
        self.info_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        self.info_frame.pack(fill=tk.X, pady=10)
        
        self.moves_label = tk.Label(
            self.info_frame, 
            text="步数: 0", 
            font=self.fonts['info'], 
            bg=self.colors['bg'],
            fg=self.colors['text_fg']
        )
        self.moves_label.pack(side=tk.LEFT, padx=10)
        
        self.time_label = tk.Label(
            self.info_frame, 
            text="时间: 0:00", 
            font=self.fonts['info'], 
            bg=self.colors['bg'],
            fg=self.colors['text_fg']
        )
        self.time_label.pack(side=tk.RIGHT, padx=10)
        
        # 棋盘区域
        self.board_frame = tk.Frame(
            self.main_frame, 
            bg=self.colors['board_bg'],
            padx=10,
            pady=10
        )
        self.board_frame.pack(pady=10)
        
        # 按钮区域
        self.btn_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        self.btn_frame.pack(pady=10)
        
        self.shuffle_btn = tk.Button(
            self.btn_frame, 
            text="打乱", 
            font=self.fonts['button'],
            bg=self.colors['btn_bg'],
            fg=self.colors['btn_fg'],
            activebackground=self.colors['btn_hover'],
            width=10,
            height=2,
            relief=tk.FLAT,
            command=self.shuffle_board
        )
        self.shuffle_btn.pack(side=tk.LEFT, padx=10)
        
        self.reset_btn = tk.Button(
            self.btn_frame, 
            text="重置", 
            font=self.fonts['button'],
            bg=self.colors['btn_bg'],
            fg=self.colors['btn_fg'],
            activebackground=self.colors['btn_hover'],
            width=10,
            height=2,
            relief=tk.FLAT,
            command=self.reset_game
        )
        self.reset_btn.pack(side=tk.LEFT, padx=10)
        
        self.hint_btn = tk.Button(
            self.btn_frame, 
            text="提示", 
            font=self.fonts['button'],
            bg=self.colors['btn_bg'],
            fg=self.colors['btn_fg'],
            activebackground=self.colors['btn_hover'],
            width=10,
            height=2,
            relief=tk.FLAT,
            command=self.show_hint
        )
        self.hint_btn.pack(side=tk.LEFT, padx=10)
        
        # 提示标签
        self.hint_label = tk.Label(
            self.main_frame, 
            text="点击数字移动到空白格\n目标：按1-15顺序排列", 
            font=self.fonts['hint'], 
            bg=self.colors['bg'],
            fg=self.colors['text_fg'],
            justify=tk.CENTER
        )
        self.hint_label.pack(pady=10)
        
        # 创建棋盘按钮
        self.buttons = []
        for i in range(self.board_size):
            row_buttons = []
            for j in range(self.board_size):
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    font=self.fonts['tile'],
                    width=5,
                    height=2,
                    relief=tk.FLAT,
                    bg=self.colors['tile_bg'],
                    fg=self.colors['tile_fg'],
                    activebackground=self.colors['tile_hover'],
                    command=lambda x=i, y=j: self.move_tile(x, y)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)
        
    def init_board(self):
        """初始化棋盘"""
        self.board = []
        num = 1
        for i in range(self.board_size):
            row = []
            for j in range(self.board_size):
                if i == self.board_size - 1 and j == self.board_size - 1:
                    row.append(0)  # 0代表空白格
                else:
                    row.append(num)
                    num += 1
            self.board.append(row)
        self.empty_pos = (self.board_size - 1, self.board_size - 1)
        self.moves = 0
        self.is_playing = False
        self.start_time = None
        self.update_moves_display()
        self.update_time_display()
        
    def update_board_display(self):
        """更新棋盘显示"""
        for i in range(self.board_size):
            for j in range(self.board_size):
                value = self.board[i][j]
                if value == 0:
                    self.buttons[i][j].config(
                        text="",
                        bg=self.colors['empty_bg']
                    )
                else:
                    self.buttons[i][j].config(
                        text=str(value),
                        bg=self.colors['tile_bg']
                    )
                    
    def update_moves_display(self):
        """更新步数显示"""
        self.moves_label.config(text=f"步数: {self.moves}")
        
    def update_time_display(self):
        """更新时间显示"""
        if self.start_time and self.is_playing:
            elapsed = int(time.time() - self.start_time)
            minutes = elapsed // 60
            seconds = elapsed % 60
            self.time_label.config(text=f"时间: {minutes}:{seconds:02d}")
            # 每1秒更新一次时间
            self.root.after(1000, self.update_time_display)
        else:
            self.time_label.config(text="时间: 0:00")
            
    def is_adjacent(self, pos1, pos2):
        """检查两个位置是否相邻"""
        x1, y1 = pos1
        x2, y2 = pos2
        return (abs(x1 - x2) == 1 and y1 == y2) or (abs(y1 - y2) == 1 and x1 == x2)
        
    def move_tile(self, x, y):
        """移动数字块"""
        if not self.is_playing:
            # 开始游戏
            self.is_playing = True
            self.start_time = time.time()
            self.update_time_display()
            
        if self.is_adjacent((x, y), self.empty_pos):
            # 交换数字块和空白格
            ex, ey = self.empty_pos
            self.board[x][y], self.board[ex][ey] = self.board[ex][ey], self.board[x][y]
            self.empty_pos = (x, y)
            self.moves += 1
            
            # 更新显示
            self.update_board_display()
            self.update_moves_display()
            
            # 检查是否获胜
            if self.check_win():
                self.show_win_message()
                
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
        
    def show_win_message(self):
        """显示获胜消息"""
        self.is_playing = False
        elapsed = int(time.time() - self.start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60
        
        message = f"恭喜你通关！\n\n"
        message += f"步数: {self.moves}\n"
        message += f"时间: {minutes}分{seconds}秒\n\n"
        message += f"你太棒了！继续加油哦！"
        
        messagebox.showinfo("通关成功！", message)
        
    def shuffle_board(self):
        """打乱棋盘"""
        # 进行大量随机移动来打乱棋盘
        # 这样可以确保棋盘是可解的
        moves_count = 100
        for _ in range(moves_count):
            # 找到所有相邻的可移动位置
            adjacent_positions = []
            ex, ey = self.empty_pos
            
            # 检查上、下、左、右四个方向
            if ex > 0:
                adjacent_positions.append((ex - 1, ey))  # 上
            if ex < self.board_size - 1:
                adjacent_positions.append((ex + 1, ey))  # 下
            if ey > 0:
                adjacent_positions.append((ex, ey - 1))  # 左
            if ey < self.board_size - 1:
                adjacent_positions.append((ex, ey + 1))  # 右
                
            # 随机选择一个相邻位置进行移动
            if adjacent_positions:
                x, y = random.choice(adjacent_positions)
                # 交换位置
                self.board[x][y], self.board[ex][ey] = self.board[ex][ey], self.board[x][y]
                self.empty_pos = (x, y)
                
        # 重置步数和时间
        self.moves = 0
        self.is_playing = False
        self.start_time = None
        
        # 更新显示
        self.update_board_display()
        self.update_moves_display()
        self.update_time_display()
        
    def reset_game(self):
        """重置游戏"""
        self.init_board()
        self.update_board_display()
        
    def show_hint(self):
        """显示提示"""
        # 提示用户下一步可以移动哪些数字
        ex, ey = self.empty_pos
        hint_numbers = []
        
        # 检查上、下、左、右四个方向
        if ex > 0:
            hint_numbers.append(self.board[ex - 1][ey])  # 上
        if ex < self.board_size - 1:
            hint_numbers.append(self.board[ex + 1][ey])  # 下
        if ey > 0:
            hint_numbers.append(self.board[ex][ey - 1])  # 左
        if ey < self.board_size - 1:
            hint_numbers.append(self.board[ex][ey + 1])  # 右
            
        # 过滤掉空白格
        hint_numbers = [num for num in hint_numbers if num != 0]
        
        if hint_numbers:
            hint_text = f"可以移动的数字: {', '.join(map(str, hint_numbers))}\n"
            hint_text += f"点击这些数字可以移动到空白格"
            messagebox.showinfo("游戏提示", hint_text)
        else:
            messagebox.showinfo("游戏提示", "游戏已经开始，点击数字进行移动！")

def main():
    """主函数"""
    root = tk.Tk()
    game = HuaRongDaoGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
