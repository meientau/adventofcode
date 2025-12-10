import a
import fileinput

print("a:")
print(sum(a.joltage_slow(battery.strip()) for battery in fileinput.input()))
print("b:")
print(sum(a.joltageb(battery.strip()) for battery in fileinput.input()))
