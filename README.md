# Autonomous_Apple_Gripper
'Autonomous Apple Harvesting Robot' with Dr. Siavash Farzan. Repository for soft robotic gripper subsystem.

creating_custom_dataset includes the necessary code to sample the spatiotemporal image on a Raspberry Pi and send the image via TCP to a host computer.

CNN_Pipeline.ipynb is the infrastructure that went into training and evaluating a model. This file is compatible with Google Colab. 

interference_on_pi.py is the fully deployed model and script necessary to sample a grasp, preprocess the force profile into a spatiotemporal image, and finally run the image through model_architecture.py to infer the category of grasp. Lastly, the inference is converted into a .txt file with a value of 1, 2, or 3 reflecting the next decision that the arm should make (move-in, move-out, or proceed with harvesting). The Husky onboard computer receives this via receive_decision_on_ubuntu.py running on the FSM.
