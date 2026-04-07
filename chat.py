
## Script: chat.py
## cd /c/DevAI/ChatGPT_Python

from tkinter import *
import customtkinter
import openai
import os
import pickle


## Send to ChatGPT
def speak():
    
    ## Check if any prompt
    if chat_entry.get():
        
        ## Confirm key, if any

        filename = "api_key"
        
        try:
            
            ## Check if file exists
            if os.path.isfile(filename):
                ## File exists; open it
                input_file = open(filename, 'rb')
                
                ## Load file data
                stuff = pickle.load(input_file)
                
                ## Place data in entry box
                api_entry.insert(END, stuff)
                
                ## Close file
                input_file.close()
                
                ## Set API key
                openai.api_key = stuff
                
                ## Create instance
                openai.Model.list()
                
                ## Define query
                response = openai.Completion.create(
                    model = "text-davinci-003",
                    prompt = chat_entry.get(),
                    temperature = 0,
                    max_tokens = 60,
                    top_p = 1.0,
                    frequency_penalty = 0.0,
                    presence_penalty = 0.0
                    )
                
                ## Display response
                my_text.insert(END, response)
                my_text.insert(END, "\n\n")
                
            else:
                ## File not exists; create it
                input_file = open(filename, 'wb')
                
                ## Close file
                input_file.close()
                
                my_text.insert(END,
                    "\n\nNeed an API key\n")
                
        except Exception as e:
            my_text.insert(END,
                f"\n\nThere was an error in key()\n\n{e}")
    
    else:
        my_text.insert(END, "\n\nNo entry")




## Clear screen
def clear():
    
    ## Clear response box
    my_text.delete(1.0, END)
    
    ## Clear entry box
    chat_entry.delete(0, END)


## Do API stuff
def key():
    
    filename = "api_key"
    
    try:
        
        ## Check if file exists
        if os.path.isfile(filename):
            ## File exists; open it
            input_file = open(filename, 'rb')
            
            ## Load file data
            stuff = pickle.load(input_file)
            
            ## Place data in entry box
            api_entry.insert(END, stuff)
            
            ## Close file
            input_file.close()
            
        else:
            ## File not exists; create it
            input_file = open(filename, 'wb')
            
            ## Close file
            input_file.close()
            
    except Exception as e:
        my_text.insert(END,
            f"\n\nThere was an error in key()\n\n{e}")
    
    
    ## Show API frame
    api_frame.pack(pady = 30)
    
    ## Set frame size
    root.geometry('600x500')
    

## Save API key
def save_key():
    
    filename = "api_key"
    
    try:
        
        ## Open file
        output_file = open(filename, 'wb')
        
        ## Output key
        pickle.dump(api_entry.get(), output_file)
        
        ## Clear entry box
        api_entry.delete(0, END)
        
        ## Close file
        output_file.close()
    
    except Exception as e:
            my_text.insert(END,
            f"\n\nThere was an error in save_key()\n\n{e}")

    ## Hide API frame and content
    api_frame.pack_forget()
    
    ## Set frame size
    root.geometry('600x370')


## Init app

## Create instace of Tkinter
root = customtkinter.CTk()

root.title("ChatGPT Bot")
root.geometry('600x370')
root.iconbitmap('ai_lt.ico')

## Set color scheme
customtkinter.set_appearance_mode("system")
customtkinter.set_default_color_theme("dark-blue")

## Create text frame
text_frame = customtkinter.CTkFrame(root)
text_frame.pack(pady = 20)

## Add text widget to get ChatGPT responses
my_text = Text(text_frame,
               bg = "#343638",
               width = 120,
               bd = 1,
               fg = "#d6d6d6",
               relief = "flat",
               wrap = WORD,
               selectbackground = "#1f538d"
               )

my_text.grid(row = 0, column = 0)

## Create scrollbar for text widget
text_scroll = customtkinter.CTkScrollbar(text_frame,
                                         command = my_text.yview)

text_scroll.grid(row = 0, column = 1,
                 sticky = "ns"
                 )

## Add the scrollbar to the textbox
my_text.configure(yscrollcommand = text_scroll.set)

## Add entry box to type stuff to ChatGPT
chat_entry = customtkinter.CTkEntry(root,
    placeholder_text = "Type something to ChatGPT...",
    width = 535,
    height = 50,
    border_width = 1
    )

chat_entry.pack(pady = 10)

## Create button frame
button_frame = customtkinter.CTkFrame(root,
    fg_color = "#ebebeb")

button_frame.pack(pady = 10)

## Create buttons

## Create Submit button
submit_button = customtkinter.CTkButton(button_frame,
    text = "Send to ChatGPT",
    command = speak
    )

submit_button.grid(row = 0, column = 0, padx = 25)

## Create Clear button
clear_button = customtkinter.CTkButton(button_frame,
    text = "Clear Response",
    command = clear
    )

clear_button.grid(row = 0, column = 1, padx = 25)

## Create API button
api_button = customtkinter.CTkButton(button_frame,
    text = "Update API Key",
    command = key
    )

api_button.grid(row = 0, column = 2, padx = 25)

## Add API key frame
api_frame = customtkinter.CTkFrame(root,
    border_width = 1)

api_frame.pack(pady = 30)

## Add API entry box
api_entry = customtkinter.CTkEntry(api_frame,
    placeholder_text = "Enter you API key",
    width = 350,
    height = 50,
    border_width = 1
    )

api_entry.grid(row = 0, column = 0,
    padx = 20,
    pady = 20
    )

## Add API key save button
api_save_button = customtkinter.CTkButton(api_frame,
    text = "Save Key",
    command = save_key
    )

api_save_button.grid(row = 0, column = 1,
    padx = 10)





## Run screen
root.mainloop()



