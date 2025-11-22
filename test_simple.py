print("🧪 SIMPLE TEST - Checking basic functionality...")

try:
    # Test basic imports
    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd
    from scipy.integrate import solve_ivp
    print("✅ All libraries imported successfully!")
    
    # Test basic numpy
    x = np.array([1, 2, 3])
    y = x * 2
    print(f"✅ NumPy works: {x} * 2 = {y}")
    
    # Test simple ODE
    def simple_system(t, y):
        return [-0.5 * y[0]]
    
    result = solve_ivp(simple_system, [0, 10], [1.0], t_eval=np.linspace(0, 10, 5))
    print("✅ ODE solver works")
    print(f"✅ Simple ODE result: {result.y[0]}")
    
    print("\n🎉 Everything is working! Now run the main model:")
    print("python3 shaft_furnace_model.py")
    
except Exception as e:
    print(f"❌ Error: {e}")