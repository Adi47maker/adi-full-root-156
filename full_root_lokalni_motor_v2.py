exec(open("full_root_lokalni_motor.py",encoding="utf-8").read().replace("sim.run(transpile(qc,sim),shots=SHOTS)","sim.run(qc,shots=SHOTS)"))
