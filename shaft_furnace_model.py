import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.integrate import solve_ivp

class ShaftFurnaceModel:
    """
    Working one-dimensional model for direct reduction shaft furnace
    Using simpler integration method
    """
    
    def __init__(self):
        # Physical constants
        self.R = 8.314  # J/mol·K
        
        # Reactor parameters
        self.H = 10.0   # Height of reduction zone (m)
        self.eps = 0.4  # Bed void fraction
        
        # Operating conditions
        self.T_gas_in = 1200  # Inlet gas temperature (K)
        self.T_solid_in = 300 # Inlet solid temperature (K)
        
        # Gas properties
        self.rho_g = 0.5      # Gas density (kg/m³)
        self.Cp_g = 1200      # Gas heat capacity (J/kg·K)
        
        # Solid properties
        self.rho_s = 3500     # Solid density (kg/m³)
        self.Cp_s = 800       # Solid heat capacity (J/kg·K)
        self.d_p = 0.015      # Pellet diameter (m)
        
        # Reaction parameters
        self.Ea = 75e3        # Activation energy (J/mol)
        self.k0 = 0.1         # Pre-exponential factor
        
        # Initialize results
        self.z = None
        self.solution = None
        
    # def reaction_rate(self, T, X, CO_conc):
    #     """
    #     Simple reaction rate for Fe2O3 -> Fe
    #     """
    #     k = self.k0 * np.exp(-self.Ea / (self.R * T))
    #     r = k * CO_conc * (1 - X)
    #     return r

    # hidrogen_version
    def reaction_rate(self, T, X, H2_conc):  # CHANGED PARAMETER NAME
        """
        Simple reaction rate for Fe2O3 -> Fe using H2
        """
        k = self.k0 * np.exp(-self.Ea / (self.R * T))
        r = k * H2_conc * (1 - X)  # CHANGED: CO → H2_conc
        return r
    # end hidrogen_version
    
    # def furnace_equations(self, z, y):
    #     """
    #     Main equations for the furnace
    #     y = [T_gas, T_solid, Reduction, CO, CO2]
    #     """
    #     T_g, T_s, X, CO, CO2 = y
        
    #     # Simple heat transfer
    #     h = 50  # Constant heat transfer coefficient (W/m²·K)
        
    #     # Reaction rate
    #     r = self.reaction_rate(T_s, X, CO)
        
    #     # Gas velocity (simplified)
    #     u_g = 2.0  # m/s
    #     u_s = 0.01 # Solid velocity (m/s)
        
    #     # Energy balances
    #     dTg_dz = -h * (T_g - T_s) / (self.rho_g * self.Cp_g * u_g)
    #     dTs_dz = h * (T_g - T_s) / (self.rho_s * self.Cp_s * u_s)
        
    #     # Mass balances
    #     dX_dz = r / u_s
    #     dCO_dz = -r * 100 / u_g
    #     dCO2_dz = r * 100 / u_g
        
    #     return [dTg_dz, dTs_dz, dX_dz, dCO_dz, dCO2_dz]

    # hidrogen_version

    def furnace_equations(self, z, y):
        """
        Main equations for the furnace
        y = [T_gas, T_solid, Reduction, H2, H2O]  # CHANGED: CO,CO2 → H2,H2O
        """
        T_g, T_s, X, H2, H2O = y  # CHANGED VARIABLES
        
        # Simple heat transfer
        h = 50  # Constant heat transfer coefficient (W/m²·K)
        
        # Reaction rate - now using H2 instead of CO
        r = self.reaction_rate(T_s, X, H2)  # CHANGED: CO → H2
        
        # Gas velocity (simplified)
        u_g = 2.0  # m/s
        u_s = 0.01 # Solid velocity (m/s)
        
        # Energy balances
        dTg_dz = -h * (T_g - T_s) / (self.rho_g * self.Cp_g * u_g)
        dTs_dz = h * (T_g - T_s) / (self.rho_s * self.Cp_s * u_s)
        
        # Mass balances - H2 is consumed, H2O is produced
        dX_dz = r / u_s
        dH2_dz = -r * 100 / u_g   # H2 decreases as reaction happens
        dH2O_dz = r * 100 / u_g   # H2O increases as reaction happens
        
        return [dTg_dz, dTs_dz, dX_dz, dH2_dz, dH2O_dz]  # CHANGED RETURN
    
    # end hidrogen_version
    
    def solve(self):
        """Solve the furnace model"""
        print("Solving furnace model...")
        
        # Height points
        self.z = np.linspace(0, self.H, 100)
        
        # Initial conditions at top of furnace
        # y0 = [
        #     self.T_gas_in,   # Gas temperature
        #     self.T_solid_in, # Solid temperature  
        #     0.0,            # Initial reduction degree
        #     0.7,            # CO concentration
        #     0.1             # CO2 concentration
        # ]

        # hidrogen_version
        # Initial conditions at top of furnace
        y0 = [
            self.T_gas_in,   # Gas temperature
            self.T_solid_in, # Solid temperature  
            0.0,            # Initial reduction degree
            0.4,            # H2 concentration (40%) - CHANGED
            0.6             # H2O concentration (60%) - CHANGED
        ]
        # end hidrogen_version
        
        # Solve the differential equations
        try:
            self.solution = solve_ivp(
                self.furnace_equations,
                [0, self.H],
                y0,
                t_eval=self.z,
                method='RK45',
                vectorized=False
            )
            
            print("✅ Model solved successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Error in solving: {e}")
            return False
    
    def plot_results(self):
        """Plot the results"""
        if self.solution is None:
            print("No solution available. Run solve() first.")
            return
        
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        
        # Temperature profiles
        axes[0,0].plot(self.z, self.solution.y[0], 'r-', label='Gas temperature', linewidth=3)
        axes[0,0].plot(self.z, self.solution.y[1], 'b-', label='Solid temperature', linewidth=3)
        axes[0,0].set_xlabel('Height (m)')
        axes[0,0].set_ylabel('Temperature (K)')
        axes[0,0].legend()
        axes[0,0].grid(True, alpha=0.3)
        axes[0,0].set_title('Temperature Distribution')
        
        # Reduction degree
        axes[0,1].plot(self.z, self.solution.y[2], 'g-', linewidth=3)
        axes[0,1].set_xlabel('Height (m)')
        axes[0,1].set_ylabel('Reduction Degree')
        axes[0,1].grid(True, alpha=0.3)
        axes[0,1].set_title('Iron Production Progress')
        
        # Gas composition
        # axes[0,2].plot(self.z, self.solution.y[3], 'r-', label='CO', linewidth=3)
        # axes[0,2].plot(self.z, self.solution.y[4], 'orange', label='CO2', linewidth=3)
        # axes[0,2].set_xlabel('Height (m)')
        # axes[0,2].set_ylabel('Concentration')
        # axes[0,2].legend()
        # axes[0,2].grid(True, alpha=0.3)
        # axes[0,2].set_title('Gas Composition')

        # Gas composition plot - UPDATE THIS PART
        axes[0,2].plot(self.z, self.solution.y[3], 'blue', label='H2', linewidth=3)    # CHANGED
        axes[0,2].plot(self.z, self.solution.y[4], 'cyan', label='H2O', linewidth=3)   # CHANGED
        axes[0,2].set_xlabel('Height (m)')
        axes[0,2].set_ylabel('Concentration')
        axes[0,2].legend()
        axes[0,2].grid(True, alpha=0.3)
        axes[0,2].set_title('Gas Composition (H2/H2O)')  # CHANGED TITLE
        
        # Temperature difference
        temp_diff = self.solution.y[0] - self.solution.y[1]
        axes[1,0].plot(self.z, temp_diff, 'purple', linewidth=3)
        axes[1,0].set_xlabel('Height (m)')
        axes[1,0].set_ylabel('ΔT (K)')
        axes[1,0].grid(True, alpha=0.3)
        axes[1,0].set_title('Temperature Difference (Gas - Solid)')
        
        # Reaction rate
        reaction_rates = []
        for i in range(len(self.z)):
            rate = self.reaction_rate(
                self.solution.y[1][i], 
                self.solution.y[2][i], 
                self.solution.y[3][i]
            )
            reaction_rates.append(rate * 1000)  # Scale for better visualization
        
        axes[1,1].plot(self.z, reaction_rates, 'red', linewidth=3)
        axes[1,1].set_xlabel('Height (m)')
        axes[1,1].set_ylabel('Reaction Rate (scaled)')
        axes[1,1].grid(True, alpha=0.3)
        axes[1,1].set_title('Reaction Rate Along Furnace')
        
        # Final reduction progress
        axes[1,2].plot(self.z, self.solution.y[2] * 100, 'blue', linewidth=3)
        axes[1,2].set_xlabel('Height (m)')
        axes[1,2].set_ylabel('Reduction (%)')
        axes[1,2].grid(True, alpha=0.3)
        axes[1,2].set_title('Reduction Percentage')
        
        plt.tight_layout()
        plt.savefig('furnace_results.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def print_results(self):
        """Print key results"""
        if self.solution is None:
            print("No solution available.")
            return
        
        print("\n" + "="*50)
        print("📊 FURNACE OPERATION RESULTS")
        print("="*50)
        print(f"Final Reduction Degree: {self.solution.y[2][-1]:.3f}")
        print(f"Final Reduction Percentage: {self.solution.y[2][-1]*100:.1f}%")
        print(f"Gas Outlet Temperature: {self.solution.y[0][-1]:.1f} K")
        print(f"Solid Outlet Temperature: {self.solution.y[1][-1]:.1f} K")
        print(f"Final CO Concentration: {self.solution.y[3][-1]:.3f}")
        print(f"Final CO2 Concentration: {self.solution.y[4][-1]:.3f}")
        
        # Find where 50% reduction occurs
        for i, reduction in enumerate(self.solution.y[2]):
            if reduction >= 0.5:
                print(f"50% Reduction achieved at: {self.z[i]:.1f} m height")
                break
    
    def export_results(self, filename='furnace_results.csv'):
        """Export results to CSV"""
        if self.solution is None:
            print("No solution available.")
            return
        
        # data = {
        #     'Height_m': self.z,
        #     'Gas_Temperature_K': self.solution.y[0],
        #     'Solid_Temperature_K': self.solution.y[1],
        #     'Reduction_Degree': self.solution.y[2],
        #     'CO_Concentration': self.solution.y[3],
        #     'CO2_Concentration': self.solution.y[4]
        # }

        data = {
            'Height_m': self.z,
            'Gas_Temperature_K': self.solution.y[0],
            'Solid_Temperature_K': self.solution.y[1],
            'Reduction_Degree': self.solution.y[2],
            'H2_Concentration': self.solution.y[3],    # CHANGED
            'H2O_Concentration': self.solution.y[4]    # CHANGED
        }
        
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"✅ Results exported to {filename}")

def run_demo():
    """Run a complete demonstration"""
    print("🏭 Direct Reduction Shaft Furnace Model")
    print("========================================")
    
    # Create and run model
    furnace = ShaftFurnaceModel()
    
    if furnace.solve():
        furnace.print_results()
        furnace.plot_results()
        furnace.export_results()
        print("\n🎉 Analysis completed successfully!")
    else:
        print("\n❌ Model failed to solve.")

# Run the demo when file is executed
if __name__ == "__main__":
    run_demo()