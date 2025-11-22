# import numpy as np
# import matplotlib.pyplot as plt
# from shaft_furnace_model import ShaftFurnaceModel

# def analyze_parameter_sensitivity():
#     """
#     This function tests how changing different parameters affects the iron production
#     """
#     print("Starting sensitivity analysis...")
    
#     # We'll test how these four parameters affect the results
#     parameters_to_test = {
#         'Gas Temperature': [1100, 1200, 1300],  # Testing low, medium, high gas temperatures
#         'Solid Temperature': [280, 300, 320],   # Testing low, medium, solid temperatures  
#         'Pellet Size': [0.01, 0.015, 0.02],     # Testing small, medium, large pellets
#         'Bed Void Fraction': [0.35, 0.4, 0.45]  # Testing different bed densities
#     }
    
#     # Create a figure with 4 subplots
#     fig, axes = plt.subplots(2, 2, figsize=(15, 12))
#     axes = axes.flatten()  # Convert to 1D array for easier handling
    
#     plot_index = 0
#     for parameter_name, parameter_values in parameters_to_test.items():
#         print(f"Testing {parameter_name}...")
        
#         final_reduction_degrees = []
        
#         for value in parameter_values:
#             # Create a new furnace model
#             furnace = ShaftFurnaceModel()
            
#             # Change the parameter we're testing
#             if parameter_name == 'Gas Temperature':
#                 furnace.T_gas_in = value
#             elif parameter_name == 'Solid Temperature':
#                 furnace.T_solid_in = value
#             elif parameter_name == 'Pellet Size':
#                 furnace.d_p = value
#             elif parameter_name == 'Bed Void Fraction':
#                 furnace.eps = value
            
#             # Solve the model
#             solution = furnace.solve()
            
#             if solution.success:
#                 # Calculate average final reduction degree
#                 final_X1 = solution.y[3][-1]  # Final Fe2O3→Fe3O4 conversion
#                 final_X2 = solution.y[4][-1]  # Final Fe3O4→FeO conversion  
#                 final_X3 = solution.y[5][-1]  # Final FeO→Fe conversion
#                 average_reduction = (final_X1 + final_X2 + final_X3) / 3.0
#                 final_reduction_degrees.append(average_reduction)
#                 print(f"  {parameter_name} = {value}: Final reduction = {average_reduction:.3f}")
#             else:
#                 print(f"  Failed for {parameter_name} = {value}")
#                 final_reduction_degrees.append(0)
        
#         # Plot the results for this parameter
#         axes[plot_index].plot(parameter_values, final_reduction_degrees, 'o-', 
#                             linewidth=3, markersize=10, color='blue')
#         axes[plot_index].set_xlabel(parameter_name)
#         axes[plot_index].set_ylabel('Final Iron Production')
#         axes[plot_index].grid(True, alpha=0.3)
#         axes[plot_index].set_title(f'Effect of {parameter_name} on Iron Production')
        
#         plot_index += 1
    
#     plt.tight_layout()
#     plt.savefig('parameter_sensitivity_results.png', dpi=300, bbox_inches='tight')
#     plt.show()
#     print("Sensitivity analysis completed! Check 'parameter_sensitivity_results.png'")

# def compare_different_operating_conditions():
#     """
#     This function compares three different operating strategies
#     """
#     print("Comparing different operating conditions...")
    
#     # Define three different operating scenarios
#     operating_scenarios = {
#         'Normal Operation': {'gas_temp': 1200, 'solid_temp': 300},
#         'High Temperature': {'gas_temp': 1300, 'solid_temp': 350},
#         'Low Temperature': {'gas_temp': 1100, 'solid_temp': 280}
#     }
    
#     plt.figure(figsize=(12, 8))
    
#     for scenario_name, conditions in operating_scenarios.items():
#         print(f"Running {scenario_name} scenario...")
        
#         # Create and configure furnace model
#         furnace = ShaftFurnaceModel()
#         furnace.T_gas_in = conditions['gas_temp']
#         furnace.T_solid_in = conditions['solid_temp']
        
#         # Solve the model
#         solution = furnace.solve()
        
#         if solution.success:
#             # Calculate overall reduction progress along the furnace height
#             reduction_progress = (solution.y[3] + solution.y[4] + solution.y[5]) / 3.0
            
#             # Plot the reduction progress
#             plt.plot(furnace.z, reduction_progress, label=scenario_name, linewidth=3)
            
#             print(f"  {scenario_name}: Final iron production = {reduction_progress[-1]:.3f}")
    
#     # Customize the plot
#     plt.xlabel('Height in Furnace (meters)')
#     plt.ylabel('Iron Production Progress')
#     plt.legend()
#     plt.grid(True, alpha=0.3)
#     plt.title('Comparison of Different Operating Conditions')
    
#     # Save the plot
#     plt.savefig('operating_conditions_comparison.png', dpi=300, bbox_inches='tight')
#     plt.show()
#     print("Operating conditions comparison completed!")

# def analyze_temperature_profiles():
#     """
#     This function specifically looks at temperature changes in the furnace
#     """
#     print("Analyzing temperature profiles...")
    
#     furnace = ShaftFurnaceModel()
#     solution = furnace.solve()
    
#     if solution.success:
#         plt.figure(figsize=(10, 6))
        
#         # Plot gas temperature
#         plt.plot(furnace.z, solution.y[0], 'red', linewidth=3, label='Gas Temperature')
        
#         # Plot solid temperature  
#         plt.plot(furnace.z, solution.y[1], 'blue', linewidth=3, label='Solid Temperature')
        
#         plt.xlabel('Height in Furnace (meters)')
#         plt.ylabel('Temperature (K)')
#         plt.legend()
#         plt.grid(True, alpha=0.3)
#         plt.title('Temperature Distribution in the Shaft Furnace')
        
#         plt.savefig('temperature_profiles.png', dpi=300, bbox_inches='tight')
#         plt.show()
#         print("Temperature analysis completed!")

# def run_all_analyses():
#     """
#     This function runs all the analyses together
#     """
#     print("=" * 60)
#     print("STARTING COMPLETE SENSITIVITY ANALYSIS")
#     print("=" * 60)
    
#     # Run all analysis functions
#     analyze_parameter_sensitivity()
#     compare_different_operating_conditions() 
#     analyze_temperature_profiles()
    
#     print("=" * 60)
#     print("ALL ANALYSES COMPLETED SUCCESSFULLY!")
#     print("=" * 60)
#     print("Generated files:")
#     print("  - parameter_sensitivity_results.png")
#     print("  - operating_conditions_comparison.png") 
#     print("  - temperature_profiles.png")
#     print("=" * 60)

# # This part makes the file runnable
# if __name__ == "__main__":
#     run_all_analyses()


import numpy as np
import matplotlib.pyplot as plt
from shaft_furnace_model import ShaftFurnaceModel

def analyze_parameter_sensitivity():
    """
    This function tests how changing different parameters affects the iron production
    """
    print("Starting sensitivity analysis...")
    
    # We'll test how these four parameters affect the results
    parameters_to_test = {
        'Gas Temperature': [1100, 1200, 1300],  # Testing low, medium, high gas temperatures
        'Solid Temperature': [280, 300, 320],   # Testing low, medium, solid temperatures  
        'Pellet Size': [0.01, 0.015, 0.02],     # Testing small, medium, large pellets
        'Bed Void Fraction': [0.35, 0.4, 0.45]  # Testing different bed densities
    }
    
    # Create a figure with 4 subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    axes = axes.flatten()  # Convert to 1D array for easier handling
    
    plot_index = 0
    for parameter_name, parameter_values in parameters_to_test.items():
        print(f"Testing {parameter_name}...")
        
        final_reduction_degrees = []
        
        for value in parameter_values:
            # Create a new furnace model
            furnace = ShaftFurnaceModel()
            
            # Change the parameter we're testing
            if parameter_name == 'Gas Temperature':
                furnace.T_gas_in = value
            elif parameter_name == 'Solid Temperature':
                furnace.T_solid_in = value
            elif parameter_name == 'Pellet Size':
                furnace.d_p = value
            elif parameter_name == 'Bed Void Fraction':
                furnace.eps = value
            
            # Solve the model
            solution = furnace.solve()
            
            if solution.success:
                # Calculate final reduction degree - FIXED FOR H2/H2O VERSION
                final_reduction = solution.y[2][-1]  # This is the reduction degree
                average_reduction = final_reduction
                final_reduction_degrees.append(average_reduction)
                print(f"  {parameter_name} = {value}: Final reduction = {average_reduction:.3f}")
            else:
                print(f"  Failed for {parameter_name} = {value}")
                final_reduction_degrees.append(0)
        
        # Plot the results for this parameter
        axes[plot_index].plot(parameter_values, final_reduction_degrees, 'o-', 
                            linewidth=3, markersize=10, color='blue')
        axes[plot_index].set_xlabel(parameter_name)
        axes[plot_index].set_ylabel('Final Iron Production')
        axes[plot_index].grid(True, alpha=0.3)
        axes[plot_index].set_title(f'Effect of {parameter_name} on Iron Production')
        
        plot_index += 1
    
    plt.tight_layout()
    plt.savefig('parameter_sensitivity_results.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("Sensitivity analysis completed! Check 'parameter_sensitivity_results.png'")

def compare_different_operating_conditions():
    """
    This function compares three different operating strategies
    """
    print("Comparing different operating conditions...")
    
    # Define three different operating scenarios
    operating_scenarios = {
        'Normal Operation': {'gas_temp': 1200, 'solid_temp': 300},
        'High Temperature': {'gas_temp': 1300, 'solid_temp': 350},
        'Low Temperature': {'gas_temp': 1100, 'solid_temp': 280}
    }
    
    plt.figure(figsize=(12, 8))
    
    for scenario_name, conditions in operating_scenarios.items():
        print(f"Running {scenario_name} scenario...")
        
        # Create and configure furnace model
        furnace = ShaftFurnaceModel()
        furnace.T_gas_in = conditions['gas_temp']
        furnace.T_solid_in = conditions['solid_temp']
        
        # Solve the model
        solution = furnace.solve()
        
        if solution.success:
            # Calculate overall reduction progress - FIXED FOR H2/H2O VERSION
            reduction_progress = solution.y[2]  # This is the reduction degree
            
            # Plot the reduction progress
            plt.plot(furnace.z, reduction_progress, label=scenario_name, linewidth=3)
            
            print(f"  {scenario_name}: Final iron production = {reduction_progress[-1]:.3f}")
    
    # Customize the plot
    plt.xlabel('Height in Furnace (meters)')
    plt.ylabel('Iron Production Progress')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.title('Comparison of Different Operating Conditions')
    
    # Save the plot
    plt.savefig('operating_conditions_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("Operating conditions comparison completed!")

def analyze_temperature_profiles():
    """
    This function specifically looks at temperature changes in the furnace
    """
    print("Analyzing temperature profiles...")
    
    furnace = ShaftFurnaceModel()
    solution = furnace.solve()
    
    if solution.success:
        plt.figure(figsize=(10, 6))
        
        # Plot gas temperature
        plt.plot(furnace.z, solution.y[0], 'red', linewidth=3, label='Gas Temperature')
        
        # Plot solid temperature  
        plt.plot(furnace.z, solution.y[1], 'blue', linewidth=3, label='Solid Temperature')
        
        plt.xlabel('Height in Furnace (meters)')
        plt.ylabel('Temperature (K)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.title('Temperature Distribution in the Shaft Furnace')
        
        plt.savefig('temperature_profiles.png', dpi=300, bbox_inches='tight')
        plt.show()
        print("Temperature analysis completed!")

def run_all_analyses():
    """
    This function runs all the analyses together
    """
    print("=" * 60)
    print("STARTING COMPLETE SENSITIVITY ANALYSIS")
    print("=" * 60)
    
    # Run all analysis functions
    analyze_parameter_sensitivity()
    compare_different_operating_conditions() 
    analyze_temperature_profiles()
    
    print("=" * 60)
    print("ALL ANALYSES COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("Generated files:")
    print("  - parameter_sensitivity_results.png")
    print("  - operating_conditions_comparison.png") 
    print("  - temperature_profiles.png")
    print("=" * 60)

# This part makes the file runnable
if __name__ == "__main__":
    run_all_analyses()