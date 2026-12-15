; 计算 F(10) = 55
ldi r16, 0          ; F(0) = 0
ldi r17, 1          ; F(1) = 1
ldi r18, 9          ; 循环 9 次
loop:
add r16, r17        ; F(n) = F(n-1) + F(n-2)
mov r19, r16        ; 暂存结果
mov r16, r17        ; 移位：previous = current
mov r17, r19        ; 移位：current = new result
dec r18             ; 计数器减 1
brne loop           ; 不为零则继续
done:
jmp done            ; 停机