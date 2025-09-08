import os 

def create_label_directory(label: str, base_path: str = "data") -> str:
    """
    Create a directory for the given label inside the base path.
    
    Args:
        label (str): The label name for which to create the directory.
        base_path (str): The base directory where the label directory will be created.
        
    Returns:
        str: The path to the created label directory.
    """
    label_path = os.path.join(base_path, label)
    os.makedirs(label_path, exist_ok=True)
    return label_path