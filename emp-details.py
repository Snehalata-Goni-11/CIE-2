import sys
if len(sys.argv) ==5:
    name=sys.argv[1]
    date=sys.argv[2]
    experience=sys.argv[3]
    location=sys.argv[4]
else:
     name="Snehalata"
     date="4-12-2025"
     experience= 3 
     location="Hubli"

print("---Employee Service Record---")
print(f"Employee name: {name}")
print(f"Join date: {date}")
print(f"Experience: {experience} years")
print(f"Location: {location}")

