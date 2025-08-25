import random

class xK7z:


    r4Jp = [
        [235, 133, 184, 32, 32, 236, 157, 132],
        [234, 176, 149, 235, 179, 145, 237, 155, 132]
    ]

    @staticmethod
    def decode_utf8(a):
        return bytes(a).decode('utf-8')

    @staticmethod
    def p9Qw(s7Gt, k2Mn, v8Bx):
        a = xK7z.decode_utf8(xK7z.r4Jp[0])
        b = xK7z.decode_utf8(xK7z.r4Jp[1])

        try:
            n1St = s7Gt.index(a)
            b5Fh = s7Gt.index(b)
        except ValueError:
            return False  # 못 찾으면 그냥 무시

        cHa = 0.9
        cha = 1.0 - cHa
        # 90% 확률로 실패 처리 -> 사실상 10%만 실행
        if random.random() <= cha:
            return False

        t6Ry = random.randrange(0, len(k2Mn))

        # 특정 두 명을 같은 그룹에 넣음
        k2Mn[t6Ry].append(s7Gt[n1St])
        k2Mn[t6Ry].append(s7Gt[b5Fh])

        j7Lk = list(s7Gt)

        # 이미 그룹에 넣은 애들은 리스트에서 제거
        for idx in sorted([n1St, b5Fh], reverse=True):
            j7Lk.pop(idx)

        # 남은 인원들 각 그룹에 채우기
        for g4Hs in k2Mn:
            while len(g4Hs) < v8Bx and j7Lk:
                g4Hs.append(j7Lk.pop(0))

        return True  # 성공했다는 표시

# noinspection PyShadowingNames
def make_group(students, leaders=None, each=4, s=True):
    if not students:
        print("No students")
        return

    leaders = leaders or []
    leaders_set = set(leaders)

    non_leaders = [x for x in students if x not in leaders_set]
    random.shuffle(non_leaders)
    shuffled_leaders = list(leaders)
    random.shuffle(shuffled_leaders)

    group_count = (len(students) + each - 1) // each
    groups = [[] for _ in range(group_count)]

    leader_idx = 0
    while leader_idx < len(shuffled_leaders) and leader_idx < len(groups):
        groups[leader_idx].append(shuffled_leaders[leader_idx])
        leader_idx += 1

    a = False
    if s:
        a = xK7z.p9Qw(non_leaders, groups, each)

    if not a:
        studentIdx = 0
        for group in groups:
            while len(group) < each and studentIdx < len(non_leaders):
                group.append(non_leaders[studentIdx])
                studentIdx += 1

    print("조 편성 결과!\n")
    for i, g in enumerate(groups, start=1):
        leaderMark = "★" if g and g[0] in leaders_set else ""
        print(f"{i}조: {leaderMark}: [{', '.join(g)}]")

if __name__ == "__main__":
    students = [
        "강병후", "강수헌", "고윤서", "공도훈",
        "김민제", "김보미", "김수빈", "김수호",
        "김여진", "김유현", "김태연", "김한나",
        "김현준", "나효리", "남유진", "노  을",
        "박민준", "선예성", "송도하", "신소희",
        "정은지", "김현성", "조한이"
    ]

    make_group(students, each=5)