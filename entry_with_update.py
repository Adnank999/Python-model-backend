import os
import sys


root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(root)
os.chdir(root)


try:
    import pygit2
    pygit2.option(pygit2.GIT_OPT_SET_OWNER_VALIDATION, 0)

    repo = pygit2.Repository(os.path.abspath(os.path.dirname(__file__)))

    branch_name = repo.head.shorthand

    remote_name = 'origin'
    remote = repo.remotes[remote_name]

    remote.fetch()

    local_branch_ref = f'refs/heads/{branch_name}'
    local_branch = repo.lookup_reference(local_branch_ref)

    remote_reference = f'refs/remotes/{remote_name}/{branch_name}'
    remote_commit = repo.revparse_single(remote_reference)

    merge_result, _ = repo.merge_analysis(remote_commit.id)

    if merge_result & pygit2.GIT_MERGE_ANALYSIS_UP_TO_DATE:
        print("Already up-to-date")
    elif merge_result & pygit2.GIT_MERGE_ANALYSIS_FASTFORWARD:
        local_branch.set_target(remote_commit.id)
        repo.head.set_target(remote_commit.id)
        repo.checkout_tree(repo.get(remote_commit.id))
        repo.reset(local_branch.target, pygit2.GIT_RESET_HARD)
        print("Fast-forward merge")
    elif merge_result & pygit2.GIT_MERGE_ANALYSIS_NORMAL:
        print("Update failed - Did you modify any file?")
except Exception as e:
    print('Update failed.')
    print(str(e))

print('Update succeeded.')
from launch import *




# import os
# import sys
# import pygit2
# from fastapi import FastAPI
# import gradio as gr
# import webui
# from fastapi.middleware.cors import CORSMiddleware
# import logging



# logging.basicConfig(level=logging.INFO)


# # Set up the root directory
# root = os.path.dirname(os.path.abspath(__file__))
# sys.path.append(root)
# os.chdir(root)

# # Git update logic
# try:
#     pygit2.option(pygit2.GIT_OPT_SET_OWNER_VALIDATION, 0)
#     repo = pygit2.Repository(os.path.abspath(os.path.dirname(__file__)))
#     branch_name = repo.head.shorthand
#     remote_name = 'origin'
#     remote = repo.remotes[remote_name]
#     remote.fetch()

#     local_branch_ref = f'refs/heads/{branch_name}'
#     local_branch = repo.lookup_reference(local_branch_ref)
#     remote_reference = f'refs/remotes/{remote_name}/{branch_name}'
#     remote_commit = repo.revparse_single(remote_reference)

#     merge_result, _ = repo.merge_analysis(remote_commit.id)

#     if merge_result & pygit2.GIT_MERGE_ANALYSIS_UP_TO_DATE:
#         print("Already up-to-date")
#     elif merge_result & pygit2.GIT_MERGE_ANALYSIS_FASTFORWARD:
#         local_branch.set_target(remote_commit.id)
#         repo.head.set_target(remote_commit.id)
#         repo.checkout_tree(repo.get(remote_commit.id))
#         repo.reset(local_branch.target, pygit2.GIT_RESET_HARD)
#         print("Fast-forward merge")
#     elif merge_result & pygit2.GIT_MERGE_ANALYSIS_NORMAL:
#         print("Update failed - Did you modify any file?")
# except Exception as e:
#     print('Update failed.')
#     print(str(e))
#     sys.exit(1)  # Exit if update fails

# print('Update succeeded.')

# # FastAPI and Gradio setup
# app = FastAPI()

# # CORS settings
# origins = [
#     "https://model-frontend-bzm-react.onrender.com/", 
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins, 
#     allow_credentials=True,
#     allow_methods=["*"],  
#     allow_headers=["*"],  
# )

# @app.get("/")
# # def read_main():
# #     return {"message": "This is your main app"}


# # def echo(text, request: gr.Request):
# #     if request:
# #         print("Request headers dictionary:", request.headers)
# #         print("IP address:", request.client.host)
# #         print("Query parameters:", dict(request.query_params))
# #     return text

# def launch_gradio():
#     webui.shared.gradio_root.launch(
#         inbrowser=False,  # Change to True if you want it to open in a browser
#         server_name="120.50.12.92",  # Ensure this matches your FastAPI server
#         server_port=8888,  # Port where Gradio will run
#         share=False,  # Set to True if you want to share the Gradio app
#         auth=None,  # Adjust if you have authentication
#         allowed_paths=[webui.modules.config.path_outputs],
#         blocked_paths=[webui.constants.AUTH_FILENAME]
#     )


# logger = logging.getLogger("uvicorn")
# logger.setLevel(logging.INFO) 

# if __name__ == "__main__":
#     import threading
#     import uvicorn

#     certfile = "C:/certificate/fashionmodel.bzm.com.bd-chain.pem"  
#     keyfile =  "C:/certificate/fashionmodel.bzm.com.bd-key.pem" 

#     # Start Gradio in a separate thread
#     gradio_thread = threading.Thread(target=launch_gradio)
#     gradio_thread.start()

#     # Start FastAPI
#     uvicorn.run(app, host="fahionmodel.bzm.com.bd", port=8888, ssl_keyfile=keyfile, ssl_certfile=certfile)  # Adjust the port if needed





