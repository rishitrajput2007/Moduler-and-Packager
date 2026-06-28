def explore_module():
    module_name = input("Enter any module name to explore: ")
    try:
        module = __import__(module_name)
        print(f"\nAvailable attributes in {module_name} module: ")
        print(dir(module))

    except ModuleNotFoundError:
        print("Module not found")