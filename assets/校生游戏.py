import time 
 
def print_slow(text, delay=0.04): 
    """文字逐字打印，营造剧情效果"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def start_game():
    """游戏开始界面"""
    # 初始化属性值
    stats = {
        "intelligence": 50,  # 智力
        "social": 50,       # 社交
        "wealth": 10        # 财富
    }
    print("=" * 40)
    print_slow("🎮 欢迎来到《人生选择模拟器》")
    print_slow("你的每一个选择，都会改变一生的轨迹")
    print("=" * 40)
    print()
    print_slow("🌟 初始属性值：")
    print_slow(f"智力：{stats['intelligence']}")
    print_slow(f"社交：{stats['social']}")
    print_slow(f"财富：{stats['wealth']}")
    print()
    time.sleep(1)
    print()
    high_school_stage(stats)

def high_school_stage(stats):
    """高中阶段：人生第一个分叉口"""
    print_slow("📚 【阶段 1：高中三年】")
    print_slow("你正处于人生关键的高中时期，未来充满未知……")
    print()
    print("请做出你的选择：")
    print("1. 好好学习，冲刺高考")
    print("2. 谈恋爱混时间，开心最重要")
    print("3. 退学打工，提前进入社会")
    print("4. 参加社团，发展兴趣特长")
    print("5. 专注体育训练，成为运动员")
    print()

    while True:
        choice = input("请输入数字 1-5：")
        if choice == "1":
            print_slow("\n你选择了：埋头苦读，为未来拼搏")
            # 提升智力，降低社交
            stats["intelligence"] += 20
            stats["social"] -= 10
            time.sleep(1)
            university_stage(way="study", stats=stats)
            break
        elif choice == "2":
            print_slow("\n你选择了：享受青春，恋爱玩乐")
            # 提升社交，降低智力
            stats["social"] += 20
            stats["intelligence"] -= 10
            time.sleep(1)
            university_stage(way="love", stats=stats)
            break
        elif choice == "3":
            print_slow("\n你选择了：放弃学业，直接打工")
            # 提升财富，降低智力
            stats["wealth"] += 15
            stats["intelligence"] -= 15
            time.sleep(1)
            work_stage(background="dropout", stats=stats)
            break
        elif choice == "4":
            print_slow("\n你选择了：参加社团，发展兴趣特长")
            # 提升社交和智力
            stats["social"] += 15
            stats["intelligence"] += 10
            time.sleep(1)
            university_stage(way="talent", stats=stats)
            break
        elif choice == "5":
            print_slow("\n你选择了：专注体育训练，成为运动员")
            # 提升社交，降低智力
            stats["social"] += 10
            stats["intelligence"] -= 5
            time.sleep(1)
            work_stage(background="athlete", stats=stats)
            break
        else:
            print_slow("输入无效，请重新选择！")

def university_stage(way, stats):
    """大学阶段：根据高中选择进入不同剧情"""
    print("\n" + "=" * 40)
    if way == "study":
        print_slow("🎓 【阶段 2：名牌大学】")
        print_slow("你凭借努力考上了重点大学，人生新起点！")
    elif way == "love":
        print_slow("🎓 【阶段 2：普通大学】")
        print_slow("你成绩一般，勉强上了一所普通大学。")
    elif way == "talent":
        print_slow("🎓 【阶段 2：艺术/特长大学】")
        print_slow("你凭借特长被艺术/专业院校录取，开启艺术之路！")
    time.sleep(1)
    print()

    print("请做出你的选择：")
    print("1. 认真考研/保研，提升学历")
    print("2. 混日子玩游戏，顺利毕业就行")
    print("3. 休学创业，追逐梦想")
    print("4. 出国留学，开阔视野")
    print("5. 参加实习，积累工作经验")
    print("6. 专注学术研究，成为学者")
    print()

    while True:
        choice = input("请输入数字 1-6：")
        if choice == "1":
            print_slow("\n你选择了：继续深造，攻读研究生")
            # 提升智力，降低财富
            stats["intelligence"] += 15
            stats["wealth"] -= 5
            time.sleep(1)
            work_stage(background="postgrad", stats=stats)
            break
        elif choice == "2":
            print_slow("\n你选择了：佛系度日，快乐摆烂")
            # 提升社交，降低智力
            stats["social"] += 10
            stats["intelligence"] -= 10
            time.sleep(1)
            work_stage(background="college_normal", stats=stats)
            break
        elif choice == "3":
            print_slow("\n你选择了：勇敢创业，赌一把未来")
            # 提升财富，降低智力
            stats["wealth"] += 20
            stats["intelligence"] -= 5
            time.sleep(1)
            work_stage(background="entrepreneur", stats=stats)
            break
        elif choice == "4":
            print_slow("\n你选择了：出国留学，开阔视野")
            # 提升智力和社交，降低财富
            stats["intelligence"] += 10
            stats["social"] += 15
            stats["wealth"] -= 10
            time.sleep(1)
            work_stage(background="overseas", stats=stats)
            break
        elif choice == "5":
            print_slow("\n你选择了：参加实习，积累工作经验")
            # 提升财富和社交
            stats["wealth"] += 10
            stats["social"] += 10
            time.sleep(1)
            work_stage(background="intern", stats=stats)
            break
        elif choice == "6":
            print_slow("\n你选择了：专注学术研究，成为学者")
            # 提升智力，降低社交
            stats["intelligence"] += 20
            stats["social"] -= 5
            time.sleep(1)
            work_stage(background="scholar", stats=stats)
            break
        else:
            print_slow("输入无效，请重新选择！")

def work_stage(background, stats):
    """工作阶段：最终结局分支"""
    print("\n" + "=" * 40)
    print_slow("💼 【阶段 3：进入社会】")
    print_slow("你正式踏入社会，人生开始定型……")
    time.sleep(1)
    print()

    # 根据背景给出对应工作选择
    if background == "dropout":
        print_slow("你没有学历，只能从底层工作做起……")
    elif background == "postgrad":
        print_slow("你拥有高学历，名企向你伸出橄榄枝！")
    elif background == "college_normal":
        print_slow("你本科学历平平，找一份普通工作不难。")
    elif background == "entrepreneur":
        print_slow("你正在创业路上，充满机遇与风险。")
    elif background == "athlete":
        print_slow("你成为职业运动员，在赛场上挥洒汗水！")
    elif background == "talent":
        print_slow("你成为艺术工作者，用才华创造价值！")
    elif background == "overseas":
        print_slow("你拥有海外留学背景，就业竞争力强！")
    elif background == "intern":
        print_slow("你有丰富的实习经验，求职优势明显！")
    elif background == "scholar":
        print_slow("你专注学术研究，成为行业专家！")
    time.sleep(1)
    print()

    print("请做出你的选择：")
    print("1. 努力内卷，拼命搞事业")
    print("2. 躺平佛系，安稳过日子")
    print("3. 辞职环游世界，追求自由")
    print()

    while True:
        choice = input("请输入数字 1/2/3：")
        print()
        time.sleep(1)

        # 根据选择更新属性
        if choice == "1":
            # 努力工作：提升财富，降低社交
            stats["wealth"] += 25
            stats["social"] -= 10
        elif choice == "2":
            # 躺平生活：提升社交，降低财富
            stats["social"] += 15
            stats["wealth"] -= 5
        elif choice == "3":
            # 环游世界：提升社交，降低财富
            stats["social"] += 20
            stats["wealth"] -= 15

        # ==================== 结局判断 ====================
        if background == "postgrad":
            if choice == "1":
                if stats["intelligence"] > 80:
                    ending("行业领袖", "🏆 你凭借超高智商和努力，成为行业领袖，影响整个行业发展！", stats)
                else:
                    ending("事业成功", "🏆 你凭借高学历+拼命努力，成为行业精英，年薪百万，家庭美满！", stats)
            elif choice == "2":
                ending("平凡一生", "🛋️ 你拥有稳定工作，朝九晚五，生活平淡但安稳幸福。", stats)
            elif choice == "3":
                ending("自由快乐", "🌍 你放下一切环游世界，虽无巨额财富，但内心自由、快乐满足。", stats)

        elif background == "college_normal":
            if choice == "1":
                ending("平凡一生", "🛋️ 你努力工作，但天赋普通，最终过上安稳平淡的生活。", stats)
            elif choice == "2":
                ending("孤独一生", "🌧️ 你长期躺平，缺乏追求，朋友渐少，晚年孤独一人。", stats)
            elif choice == "3":
                ending("自由快乐", "🌍 你勇敢追求诗和远方，活得潇洒自在，无怨无悔。", stats)

        elif background == "entrepreneur":
            if choice == "1":
                if stats["wealth"] > 70:
                    ending("商业帝国", "💰 你创建了商业帝国，成为亿万富翁，影响全球经济！", stats)
                else:
                    ending("事业成功", "🏆 你抓住机遇，创业成功，身价千万，人生赢家！", stats)
            elif choice == "2":
                ending("穷困潦倒", "💸 创业失败后你一蹶不振，生活拮据，一事无成。", stats)
            elif choice == "3":
                ending("自由快乐", "🌍 你看淡成败，放弃事业追求自由，活得通透快乐。", stats)

        elif background == "dropout":
            if choice == "1":
                ending("平凡一生", "🛋️ 你靠勤劳踏实工作，虽然辛苦，但衣食无忧，家庭和睦。", stats)
            elif choice == "2":
                ending("穷困潦倒", "💸 你学历低又不努力，生活贫困，日子艰难。", stats)
            elif choice == "3":
                ending("早婚幸福", "💍 你早早结婚生子，虽然不富裕，但家庭温暖，一生幸福。", stats)
        elif background == "athlete":
            if choice == "1":
                if stats["social"] > 70:
                    ending("体育传奇", "⚽ 你成为体育界传奇人物，影响力超越体育本身！", stats)
                else:
                    ending("体育明星", "🏅 你成为顶级运动员，获得世界冠军，名利双收！", stats)
            elif choice == "2":
                ending("平凡教练", "🏃 你退役后成为教练，培养新人，生活充实。", stats)
            elif choice == "3":
                ending("自由旅行", "🌍 你退役后环游世界，用运动精神探索各地。", stats)
        elif background == "talent":
            if choice == "1":
                ending("艺术大师", "🎨 你成为知名艺术家，作品被收藏，影响力深远！", stats)
            elif choice == "2":
                ending("艺术教师", "📚 你成为艺术教师，培养学生，传递美学。", stats)
            elif choice == "3":
                ending("自由创作", "🌍 你背起行囊，边旅行边创作，灵感无限。", stats)
        elif background == "overseas":
            if choice == "1":
                ending("国际精英", "🌎 你成为跨国公司高管，年薪千万，全球人脉广泛！", stats)
            elif choice == "2":
                ending("海归白领", "💼 你回国找了份稳定工作，生活品质高，日子舒适。", stats)
            elif choice == "3":
                ending("全球旅行", "✈️ 你利用海外经验，环游世界，体验不同文化。", stats)
        elif background == "intern":
            if choice == "1":
                ending("职场达人", "💪 你凭借丰富经验，快速晋升，成为公司骨干！", stats)
            elif choice == "2":
                ending("稳定工作", "🏢 你找到一份稳定工作，朝九晚五，生活规律。", stats)
            elif choice == "3":
                ending("自由职业", "💻 你成为自由职业者，时间灵活，收入可观。", stats)
        elif background == "scholar":
            if choice == "1":
                if stats["intelligence"] > 90:
                    ending("科学巨匠", "🔬 你成为科学巨匠，改变人类认知，名留青史！", stats)
                else:
                    ending("学术泰斗", "🔬 你成为学术权威，发表多篇论文，影响深远！", stats)
            elif choice == "2":
                ending("大学教授", "🎓 你成为大学教授，培养学生，桃李满天下。", stats)
            elif choice == "3":
                ending("学术旅行", "🌍 你边研究边旅行，在世界各地进行学术交流。", stats)
        break

def ending(title, desc, stats):
    """结局展示"""
    print("=" * 50)
    print_slow(f"🔚 你的人生结局：【{title}】")
    print()
    print_slow(desc)
    print()
    print_slow("📊 你的人生属性：")
    print_slow(f"智力：{stats['intelligence']}")
    print_slow(f"社交：{stats['social']}")
    print_slow(f"财富：{stats['wealth']}")
    print("=" * 50)
    print()
    print_slow("游戏结束！感谢游玩 ~")
    print()
    while True:
        restart = input("是否重新开始游戏？(y/n)：")
        if restart.lower() == "y":
            print()
            start_game()
            break
        elif restart.lower() == "n":
            print_slow("再见！期待下次再见 ~")
            break
        else:
            print_slow("输入无效，请重新选择！")

# 启动游戏
if __name__ == "__main__":
    start_game()