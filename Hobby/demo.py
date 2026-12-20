from tiny8 import CPU, assemble_file

cpu = CPU()
cpu.load_program(assemble_file("fibonacci.asm"))
cpu.run()

print("Sorted:", [cpu.read_ram(i) for i in range(0x60, 0x80)])
