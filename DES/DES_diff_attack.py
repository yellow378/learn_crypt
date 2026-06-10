# DES 的 8 个 S 盒（4×16 查找表）
# 每个 S 盒的输入为 6 位，输出为 4 位
# 行索引由输入的第1位和第6位组成（0~3），列索引由中间4位组成（0~15）

S1 = [
    [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
    [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
    [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
    [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
]

S2 = [
    [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
    [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
    [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
    [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
]

S3 = [
    [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
    [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
    [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
    [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
]

S4 = [
    [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
    [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
    [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
    [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
]

S5 = [
    [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
    [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
    [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
    [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
]

S6 = [
    [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
    [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
    [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
    [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
]

S7 = [
    [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
    [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
    [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
    [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
]

S8 = [
    [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
    [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
    [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
    [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
]

# 所有 S 盒的列表，方便批量访问
S_BOXES = [S1, S2, S3, S4, S5, S6, S7, S8]


def cal_row(x):
    """S 盒行索引：取第 1 位(bit5)和第 6 位(bit0)"""
    return ((x >> 5) & 1) << 1 | (x & 1)


def cal_col(x):
    """S 盒列索引：取中间 4 位(bit4~bit1)"""
    return (x >> 1) & 0xF


def cal_sbox_out(index, x):
    """查 S 盒：index=0~7 对应 S1~S8，x 为 6 位输入"""
    return S_BOXES[index][cal_row(x)][cal_col(x)]


# DES E 扩展置换表（1-based，32 位 → 48 位）
# 表中每个值表示输出对应位取自输入的哪一位（1=MSB, 32=LSB）
E_TABLE = [
    32,  1,  2,  3,  4,  5,
     4,  5,  6,  7,  8,  9,
     8,  9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32,  1,
]


def cal_E(x):
    """DES E 扩展：32 位输入 → 48 位输出"""
    result = 0
    for pos in E_TABLE:
        # DES 1-based（1=MSB, 32=LSB）→ Python 0-based: 32 - pos
        bit = (x >> (32 - pos)) & 1
        result = (result << 1) | bit
    return result


# DES P 置换表（1-based，32 位 → 32 位）
# 输出第 i 位来自输入第 P_TABLE[i-1] 位
P_TABLE = [
    16,  7, 20, 21,
    29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2,  8, 24, 14,
    32, 27,  3,  9,
    19, 13, 30,  6,
    22, 11,  4, 25,
]


def cal_P(x):
    """DES P 置换：32 位输入 → 32 位输出"""
    result = 0
    for pos in P_TABLE:
        bit = (x >> (32 - pos)) & 1
        result = (result << 1) | bit
    return result


def cal_P_inv(x):
    """DES P 逆置换：32 位输入 → 32 位输出"""
    # 由 P 表构建逆表：P_TABLE[i]=j → P_INV[j-1]=i+1
    p_inv = [0] * 32
    for i, j in enumerate(P_TABLE):
        p_inv[j - 1] = i + 1

    result = 0
    for pos in p_inv:
        bit = (x >> (32 - pos)) & 1
        result = (result << 1) | bit
    return result


def cal_s_diff_table(index, in_diff, out_diff):
    """对指定 S 盒，找出所有满足 输入差分→输出差分 的输入 x
       index: 1~8 对应 S1~S8
       in_diff: 6 位输入差分
       out_diff: 4 位输出差分
       返回满足条件的 x 列表"""
    out = []
    index = index - 1  # 转为 0-based
    for i in range(2 ** 6):
        x = i
        y = x ^ in_diff

        sx = cal_sbox_out(index, x)
        sy = cal_sbox_out(index, y)
        s_out_diff = sx ^ sy

        if out_diff == s_out_diff:
            out.append(x)
    return out


def cal_left_right(x):
    """拆分 64 位 DES 块为左 32 位和右 32 位"""
    L = (x >> 32) & 0xFFFFFFFF
    R = x & 0xFFFFFFFF
    return L, R


# ============================================================
# 差分攻击主流程
# ============================================================

# 1. 已知固定差分的明文对，以及加密后的密文对
plaintext_pairs = [
    [0x748502CD38451097, 0x3874756438451097],
    [0x486911026ACDFF31, 0x375BD31F6ACDFF31],
    [0x357418DA013FEC86, 0x12549847013FEC86],
]

ciphertext_pairs = [
    [0x03C70306D8A09F10, 0x78560A0960E6D4CB],
    [0x45FA285BE5ADC730, 0x134F7915AC253457],
    [0xD8A31B2F28BBC5CF, 0x0F317AC2B23CB944],
]

print("========明文对========")
for plaintext in plaintext_pairs:
    texts = [f'{text:016x}' for text in plaintext]
    print(f'{texts}, xor: {plaintext[0] ^ plaintext[1]:016x}')

print("========密文对========")
for ciphertext in ciphertext_pairs:
    texts = [f'{text:016x}' for text in ciphertext]
    print(f'{texts}, xor: {ciphertext[0] ^ ciphertext[1]:016x}')

# 密钥计数器
key_counter = [[0] * 64 for _ in range(8)]

for i in range(len(plaintext_pairs)):
    print('\n\n')
    print(f'对于第{i+1}对输入输出')
    L0, R0 = cal_left_right(plaintext_pairs[i][0])
    La0, Ra0 = cal_left_right(plaintext_pairs[i][1])

    L3, R3 = cal_left_right(ciphertext_pairs[i][0])
    La3, Ra3 = cal_left_right(ciphertext_pairs[i][1])
    
    R3_diff = R3 ^ Ra3
    L0_diff = L0 ^ La0

    E = cal_E(L3)
    Ea = cal_E(La3)
    E_diff = E ^ Ea
    print("========E 扩展结果========")
    print(f'L3={L3:08x}, E(R3)={E:048b}')
    print(f'La3={La3:08x}, E(Ra3)={Ea:048b}')
    print(f'E 差分={E_diff:048b}')

    print("========C差分========")
    C_diff = cal_P_inv(R3_diff ^ L0_diff)
    print(f"C差分={C_diff:032b}")

    print("========计算每个S盒可能的输入 ^ E========")
    # E_diff 48 位等分成 8 组 6 位，C_diff 32 位等分成 8 组 4 位
    # 对每个 S 盒查差分分布表，结果 XOR 对应的 E 片段 → 得到可能的轮密钥候选

    for s_idx in range(8):
        # 从 MSB 开始取：S1 取最高 6/4 位，S8 取最低 6/4 位
        e_shift = (7 - s_idx) * 6
        c_shift = (7 - s_idx) * 4

        e_6bit = (E_diff >> e_shift) & 0x3F    # 6 位 E 差分
        c_4bit = (C_diff >> c_shift) & 0xF     # 4 位 C 差分
        e_slice = (E >> e_shift) & 0x3F         # 第一个密文对应的 E 片段

        candidates = cal_s_diff_table(s_idx + 1, e_6bit, c_4bit)

        # 每个候选 x 异或 E 片段，得到可能的轮密钥片段
        key_bits = [x ^ e_slice for x in candidates]

        print(f'S{s_idx + 1}: E差分={e_6bit:06b}, C差分={c_4bit:04b}, '
              f'候选输入={[f"{x:06b}" for x in candidates]}, '
              f'候选密钥片段={[f"{k:06b}" for k in key_bits]}')
        
        # 计数器增加
        for key in key_bits:
            key_counter[s_idx][key] = key_counter[s_idx][key]  + 1


print("===================================================")
print("根据计数器推导J")
for i in range(8):
    for j in range(64):
        if key_counter[i][j] == 3:
            print(f'S{i+1} : {j:06b}')
            break

print("===================================================")
print("根据自密钥扩展函数推导K")