# 1. جدول S-Box (مبسط لأغراض التمرين)
S_BOX = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    # ... يمكن إكمال الجدول بالقيم القياسية لـ AES
]

def sub_bytes(state):
    """مرحلة استبدال البايتات"""
    for r in range(4):
        for c in range(4):
            # نقوم باستبدال كل قيمة من الـ S-Box (هنا تم استخدام قيمة افتراضية للتبسيط)
            state[r][c] = S_BOX[state[r][c] % 16] 
    return state

def shift_rows(state):
    """مرحلة إزاحة الصفوف"""
    # الصف 0: لا إزاحة
    # الصف 1: إزاحة لليسار بمقدار 1
    state[1] = state[1][1:] + state[1][:1]
    # الصف 2: إزاحة لليسار بمقدار 2
    state[2] = state[2][2:] + state[2][:2]
    # الصف 3: إزاحة لليسار بمقدار 3
    state[3] = state[3][3:] + state[3][:3]
    return state

def add_round_key(state, round_key):
    """مرحلة إضافة مفتاح الجولة (XOR)"""
    for r in range(4):
        for c in range(4):
            state[r][c] ^= round_key[r][c]
    return state

# مثال لمصفوفة الحالة (State Matrix) 4x4
state_matrix = [
    [0x32, 0x88, 0x31, 0xe0],
    [0x43, 0x5a, 0x31, 0x37],
    [0xf6, 0x30, 0x98, 0x07],
    [0xa8, 0x8d, 0xa2, 0x34]
]

# مفتاح افتراضي للجولة
round_key = [
    [0x2b, 0x28, 0xab, 0x09],
    [0x7e, 0xae, 0xf7, 0xcf],
    [0x15, 0xd2, 0x15, 0x4f],
    [0x16, 0xa6, 0x88, 0x3c]
]

# تنفيذ المراحل بالترتيب
print("المصفوفة الأصلية:", state_matrix[0])

state = sub_bytes(state_matrix)
print("بعد SubBytes:", state[0])

state = shift_rows(state)
print("بعد ShiftRows:", state[0])

state = add_round_key(state, round_key)
print("بعد AddRoundKey:", state[0])
