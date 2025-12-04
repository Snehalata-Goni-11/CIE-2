import sys
if len(sys.argv) ==5:
    name=sys.argv[1]
    date=sys.argv[2]
    experience=sys.argv[3]
    location=sys.argv[4]
    print("User provided details")
else:
     name="Snehalata"
     date=4-12-2025
     experience=3 
     location="Hubli"
     print("No input given-using default employee values")

     print("---Employee Service Record---")
     print("Employee name:{name}")
     print("Join date:{date}")
     print("Experience:{experience}years")
     print("Location:{location}")
