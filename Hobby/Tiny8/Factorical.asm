start:
    ldi r18,5
    ldi r16,1
    cpi r18,2
    brlt done

loop:
    mul r16,r18
    mov r16,r0

    dec r18

    cpi r18,2
    brge loop

done:
    jmp done