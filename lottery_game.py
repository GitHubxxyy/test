#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
彩票程序 (Lottery Program)
支持多种彩票游戏类型的完整彩票系统
"""

import random
import json
import os
from datetime import datetime
from typing import List, Dict, Tuple
import time

class LotteryGame:
    def __init__(self):
        self.game_history = []
        self.history_file = "lottery_history.json"
        self.load_history()
    
    def load_history(self):
        """加载游戏历史记录"""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.game_history = json.load(f)
        except Exception as e:
            print(f"加载历史记录失败: {e}")
            self.game_history = []
    
    def save_history(self):
        """保存游戏历史记录"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.game_history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存历史记录失败: {e}")
    
    def add_to_history(self, game_type: str, user_numbers: List[int], 
                      winning_numbers: List[int], special_numbers: List[int] = None,
                      prize: str = "无奖", matches: int = 0):
        """添加游戏记录到历史"""
        record = {
            "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "游戏类型": game_type,
            "我的号码": user_numbers,
            "中奖号码": winning_numbers,
            "特别号码": special_numbers,
            "命中数量": matches,
            "奖励": prize
        }
        self.game_history.append(record)
        self.save_history()

class TraditionalLottery(LotteryGame):
    """传统彩票 (双色球风格)"""
    
    def __init__(self):
        super().__init__()
        self.red_balls_range = (1, 33)  # 红球范围
        self.blue_balls_range = (1, 17)  # 蓝球范围 (1-16)
        self.red_balls_count = 6  # 红球数量
        self.blue_balls_count = 1  # 蓝球数量
    
    def generate_winning_numbers(self) -> Tuple[List[int], List[int]]:
        """生成中奖号码"""
        red_balls = sorted(random.sample(range(*self.red_balls_range), self.red_balls_count))
        blue_balls = [random.randint(self.blue_balls_range[0], self.blue_balls_range[1]-1)]
        return red_balls, blue_balls
    
    def get_user_numbers(self) -> Tuple[List[int], List[int]]:
        """获取用户选择的号码"""
        print(f"\n=== 双色球彩票 ===")
        print(f"请选择 {self.red_balls_count} 个红球号码 ({self.red_balls_range[0]}-{self.red_balls_range[1]-1})")
        print(f"请选择 {self.blue_balls_count} 个蓝球号码 ({self.blue_balls_range[0]}-{self.blue_balls_range[1]-1})")
        
        # 红球选择
        red_balls = []
        while len(red_balls) < self.red_balls_count:
            try:
                choice = input(f"请输入第 {len(red_balls)+1} 个红球号码 (或输入 'r' 随机选择): ").strip()
                if choice.lower() == 'r':
                    remaining = self.red_balls_count - len(red_balls)
                    available = [i for i in range(*self.red_balls_range) if i not in red_balls]
                    red_balls.extend(random.sample(available, remaining))
                    break
                
                num = int(choice)
                if self.red_balls_range[0] <= num < self.red_balls_range[1] and num not in red_balls:
                    red_balls.append(num)
                    print(f"已选择红球: {sorted(red_balls)}")
                else:
                    print(f"无效号码或已选择！请输入 {self.red_balls_range[0]}-{self.red_balls_range[1]-1} 之间的未选号码")
            except ValueError:
                print("请输入有效数字！")
        
        red_balls = sorted(red_balls)
        
        # 蓝球选择
        blue_balls = []
        while len(blue_balls) < self.blue_balls_count:
            try:
                choice = input(f"请输入蓝球号码 (或输入 'r' 随机选择): ").strip()
                if choice.lower() == 'r':
                    blue_balls = [random.randint(self.blue_balls_range[0], self.blue_balls_range[1]-1)]
                    break
                
                num = int(choice)
                if self.blue_balls_range[0] <= num < self.blue_balls_range[1]:
                    blue_balls.append(num)
                    break
                else:
                    print(f"无效号码！请输入 {self.blue_balls_range[0]}-{self.blue_balls_range[1]-1} 之间的号码")
            except ValueError:
                print("请输入有效数字！")
        
        return red_balls, blue_balls
    
    def calculate_prize(self, user_red: List[int], user_blue: List[int], 
                       win_red: List[int], win_blue: List[int]) -> Tuple[str, int]:
        """计算奖金"""
        red_matches = len(set(user_red) & set(win_red))
        blue_matches = len(set(user_blue) & set(win_blue))
        
        total_matches = red_matches + blue_matches
        
        # 奖金等级判定
        if red_matches == 6 and blue_matches == 1:
            return "一等奖 🎉🎉🎉 (1000万元)", total_matches
        elif red_matches == 6:
            return "二等奖 🎉🎉 (100万元)", total_matches
        elif red_matches == 5 and blue_matches == 1:
            return "三等奖 🎉 (3000元)", total_matches
        elif red_matches == 5 or (red_matches == 4 and blue_matches == 1):
            return "四等奖 (200元)", total_matches
        elif red_matches == 4 or (red_matches == 3 and blue_matches == 1):
            return "五等奖 (10元)", total_matches
        elif blue_matches == 1:
            return "六等奖 (5元)", total_matches
        else:
            return "谢谢参与", total_matches
    
    def play(self):
        """开始游戏"""
        print("\n" + "="*50)
        print("🎲 双色球彩票游戏 🎲")
        print("="*50)
        
        # 获取用户号码
        user_red, user_blue = self.get_user_numbers()
        
        print(f"\n你选择的号码:")
        print(f"红球: {user_red}")
        print(f"蓝球: {user_blue}")
        print("\n正在开奖...")
        
        # 模拟开奖过程
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(1)
        print("\n")
        
        # 生成中奖号码
        win_red, win_blue = self.generate_winning_numbers()
        
        print("🎯 开奖结果:")
        print(f"红球: {win_red}")
        print(f"蓝球: {win_blue}")
        
        # 计算结果
        prize, matches = self.calculate_prize(user_red, user_blue, win_red, win_blue)
        
        print(f"\n📊 结果分析:")
        print(f"红球命中: {len(set(user_red) & set(win_red))} 个")
        print(f"蓝球命中: {len(set(user_blue) & set(win_blue))} 个")
        print(f"🏆 {prize}")
        
        # 保存记录
        self.add_to_history("双色球", user_red + user_blue, win_red + win_blue, 
                           None, prize, matches)
        
        return prize != "谢谢参与"

class PowerballLottery(LotteryGame):
    """强力球彩票"""
    
    def __init__(self):
        super().__init__()
        self.main_range = (1, 70)
        self.power_range = (1, 27)  # 强力球范围 (1-26)
        self.main_count = 5
        self.power_count = 1
    
    def generate_winning_numbers(self) -> Tuple[List[int], List[int]]:
        """生成中奖号码"""
        main_numbers = sorted(random.sample(range(*self.main_range), self.main_count))
        power_number = [random.randint(self.power_range[0], self.power_range[1]-1)]
        return main_numbers, power_number
    
    def get_user_numbers(self) -> Tuple[List[int], List[int]]:
        """获取用户选择的号码"""
        print(f"\n=== 强力球彩票 ===")
        print(f"请选择 {self.main_count} 个主号码 ({self.main_range[0]}-{self.main_range[1]-1})")
        print(f"请选择 {self.power_count} 个强力球号码 ({self.power_range[0]}-{self.power_range[1]-1})")
        
        # 主号码选择
        main_numbers = []
        while len(main_numbers) < self.main_count:
            try:
                choice = input(f"请输入第 {len(main_numbers)+1} 个主号码 (或输入 'r' 随机选择): ").strip()
                if choice.lower() == 'r':
                    remaining = self.main_count - len(main_numbers)
                    available = [i for i in range(*self.main_range) if i not in main_numbers]
                    main_numbers.extend(random.sample(available, remaining))
                    break
                
                num = int(choice)
                if self.main_range[0] <= num < self.main_range[1] and num not in main_numbers:
                    main_numbers.append(num)
                    print(f"已选择主号码: {sorted(main_numbers)}")
                else:
                    print(f"无效号码或已选择！请输入 {self.main_range[0]}-{self.main_range[1]-1} 之间的未选号码")
            except ValueError:
                print("请输入有效数字！")
        
        main_numbers = sorted(main_numbers)
        
        # 强力球选择
        power_number = []
        while len(power_number) < self.power_count:
            try:
                choice = input(f"请输入强力球号码 (或输入 'r' 随机选择): ").strip()
                if choice.lower() == 'r':
                    power_number = [random.randint(self.power_range[0], self.power_range[1]-1)]
                    break
                
                num = int(choice)
                if self.power_range[0] <= num < self.power_range[1]:
                    power_number.append(num)
                    break
                else:
                    print(f"无效号码！请输入 {self.power_range[0]}-{self.power_range[1]-1} 之间的号码")
            except ValueError:
                print("请输入有效数字！")
        
        return main_numbers, power_number
    
    def calculate_prize(self, user_main: List[int], user_power: List[int], 
                       win_main: List[int], win_power: List[int]) -> Tuple[str, int]:
        """计算奖金"""
        main_matches = len(set(user_main) & set(win_main))
        power_matches = len(set(user_power) & set(win_power))
        
        total_matches = main_matches + power_matches
        
        # 强力球奖金等级
        if main_matches == 5 and power_matches == 1:
            return "头奖 🎊🎊🎊 (10亿美元)", total_matches
        elif main_matches == 5:
            return "二等奖 🎊🎊 (100万美元)", total_matches
        elif main_matches == 4 and power_matches == 1:
            return "三等奖 🎊 (5万美元)", total_matches
        elif main_matches == 4:
            return "四等奖 (100美元)", total_matches
        elif main_matches == 3 and power_matches == 1:
            return "五等奖 (100美元)", total_matches
        elif main_matches == 3:
            return "六等奖 (7美元)", total_matches
        elif main_matches == 2 and power_matches == 1:
            return "七等奖 (7美元)", total_matches
        elif main_matches == 1 and power_matches == 1:
            return "八等奖 (4美元)", total_matches
        elif power_matches == 1:
            return "九等奖 (4美元)", total_matches
        else:
            return "谢谢参与", total_matches
    
    def play(self):
        """开始游戏"""
        print("\n" + "="*50)
        print("🎰 强力球彩票游戏 🎰")
        print("="*50)
        
        # 获取用户号码
        user_main, user_power = self.get_user_numbers()
        
        print(f"\n你选择的号码:")
        print(f"主号码: {user_main}")
        print(f"强力球: {user_power}")
        print("\n正在开奖...")
        
        # 模拟开奖过程
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(1)
        print("\n")
        
        # 生成中奖号码
        win_main, win_power = self.generate_winning_numbers()
        
        print("🎯 开奖结果:")
        print(f"主号码: {win_main}")
        print(f"强力球: {win_power}")
        
        # 计算结果
        prize, matches = self.calculate_prize(user_main, user_power, win_main, win_power)
        
        print(f"\n📊 结果分析:")
        print(f"主号码命中: {len(set(user_main) & set(win_main))} 个")
        print(f"强力球命中: {len(set(user_power) & set(win_power))} 个")
        print(f"🏆 {prize}")
        
        # 保存记录
        self.add_to_history("强力球", user_main + user_power, win_main + win_power, 
                           None, prize, matches)
        
        return prize != "谢谢参与"

class SimpleLottery(LotteryGame):
    """简单数字彩票"""
    
    def __init__(self):
        super().__init__()
        self.number_range = (1, 50)
        self.numbers_count = 6
    
    def generate_winning_numbers(self) -> List[int]:
        """生成中奖号码"""
        return sorted(random.sample(range(*self.number_range), self.numbers_count))
    
    def get_user_numbers(self) -> List[int]:
        """获取用户选择的号码"""
        print(f"\n=== 简单数字彩票 ===")
        print(f"请选择 {self.numbers_count} 个不同的号码 ({self.number_range[0]}-{self.number_range[1]-1})")
        
        numbers = []
        while len(numbers) < self.numbers_count:
            try:
                choice = input(f"请输入第 {len(numbers)+1} 个号码 (或输入 'r' 随机选择): ").strip()
                if choice.lower() == 'r':
                    remaining = self.numbers_count - len(numbers)
                    available = [i for i in range(*self.number_range) if i not in numbers]
                    numbers.extend(random.sample(available, remaining))
                    break
                
                num = int(choice)
                if self.number_range[0] <= num < self.number_range[1] and num not in numbers:
                    numbers.append(num)
                    print(f"已选择号码: {sorted(numbers)}")
                else:
                    print(f"无效号码或已选择！请输入 {self.number_range[0]}-{self.number_range[1]-1} 之间的未选号码")
            except ValueError:
                print("请输入有效数字！")
        
        return sorted(numbers)
    
    def calculate_prize(self, user_numbers: List[int], winning_numbers: List[int]) -> Tuple[str, int]:
        """计算奖金"""
        matches = len(set(user_numbers) & set(winning_numbers))
        
        if matches == 6:
            return "头奖 🌟🌟🌟 (100万元)", matches
        elif matches == 5:
            return "二等奖 🌟🌟 (1万元)", matches
        elif matches == 4:
            return "三等奖 🌟 (500元)", matches
        elif matches == 3:
            return "四等奖 (50元)", matches
        elif matches == 2:
            return "五等奖 (10元)", matches
        else:
            return "谢谢参与", matches
    
    def play(self):
        """开始游戏"""
        print("\n" + "="*50)
        print("🎲 简单数字彩票 🎲")
        print("="*50)
        
        # 获取用户号码
        user_numbers = self.get_user_numbers()
        
        print(f"\n你选择的号码: {user_numbers}")
        print("\n正在开奖...")
        
        # 模拟开奖过程
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(1)
        print("\n")
        
        # 生成中奖号码
        winning_numbers = self.generate_winning_numbers()
        
        print(f"🎯 中奖号码: {winning_numbers}")
        
        # 计算结果
        prize, matches = self.calculate_prize(user_numbers, winning_numbers)
        
        print(f"\n📊 结果分析:")
        print(f"命中号码: {sorted(list(set(user_numbers) & set(winning_numbers)))}")
        print(f"命中数量: {matches} 个")
        print(f"🏆 {prize}")
        
        # 保存记录
        self.add_to_history("简单数字彩票", user_numbers, winning_numbers, 
                           None, prize, matches)
        
        return prize != "谢谢参与"

def show_history():
    """显示游戏历史"""
    try:
        if os.path.exists("lottery_history.json"):
            with open("lottery_history.json", 'r', encoding='utf-8') as f:
                history = json.load(f)
            
            if not history:
                print("暂无游戏记录")
                return
            
            print("\n" + "="*60)
            print("🏆 游戏历史记录 🏆")
            print("="*60)
            
            total_games = len(history)
            winning_games = len([h for h in history if h["奖励"] != "谢谢参与"])
            
            print(f"总游戏次数: {total_games}")
            print(f"中奖次数: {winning_games}")
            print(f"中奖率: {winning_games/total_games*100:.1f}%" if total_games > 0 else "中奖率: 0%")
            print()
            
            # 显示最近10次记录
            recent_history = history[-10:]
            for i, record in enumerate(recent_history, 1):
                print(f"第 {len(history)-len(recent_history)+i} 次游戏:")
                print(f"  时间: {record['时间']}")
                print(f"  游戏: {record['游戏类型']}")
                print(f"  我的号码: {record['我的号码']}")
                print(f"  中奖号码: {record['中奖号码']}")
                if record.get('特别号码'):
                    print(f"  特别号码: {record['特别号码']}")
                print(f"  命中: {record['命中数量']} 个")
                print(f"  结果: {record['奖励']}")
                print("-" * 40)
        else:
            print("暂无游戏记录")
    except Exception as e:
        print(f"读取历史记录失败: {e}")

def main():
    """主程序"""
    print("🎉 欢迎来到彩票游戏中心 🎉")
    
    while True:
        print("\n" + "="*50)
        print("请选择游戏类型:")
        print("1. 双色球彩票 (传统彩票)")
        print("2. 强力球彩票 (国际彩票)")
        print("3. 简单数字彩票")
        print("4. 查看游戏历史")
        print("5. 退出游戏")
        print("="*50)
        
        try:
            choice = input("请输入选择 (1-5): ").strip()
            
            if choice == '1':
                game = TraditionalLottery()
                won = game.play()
                if won:
                    print("\n🎊 恭喜中奖！")
                    print("继续保持好运气！")
                else:
                    print("\n💪 继续努力，下次一定中奖！")
                    
            elif choice == '2':
                game = PowerballLottery()
                won = game.play()
                if won:
                    print("\n🎊 恭喜中奖！")
                    print("继续保持好运气！")
                else:
                    print("\n💪 继续努力，下次一定中奖！")
                    
            elif choice == '3':
                game = SimpleLottery()
                won = game.play()
                if won:
                    print("\n🎊 恭喜中奖！")
                    print("继续保持好运气！")
                else:
                    print("\n💪 继续努力，下次一定中奖！")
                    
            elif choice == '4':
                show_history()
                
            elif choice == '5':
                print("\n感谢游戏，祝您好运！🍀")
                break
                
            else:
                print("无效选择，请重新输入！")
                
        except KeyboardInterrupt:
            print("\n\n游戏被中断，再见！")
            break
        except Exception as e:
            print(f"发生错误: {e}")
            print("请重试！")
        
        # 询问是否继续
        if choice in ['1', '2', '3']:
            while True:
                continue_choice = input("\n是否继续游戏？(y/n): ").strip().lower()
                if continue_choice in ['n', 'no', '否']:
                    print("\n感谢游戏，祝您好运！🍀")
                    return
                elif continue_choice in ['y', 'yes', '是']:
                    break
                else:
                    print("请输入 y/yes/是 或 n/no/否")

if __name__ == "__main__":
    main()