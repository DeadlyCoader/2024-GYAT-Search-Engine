from tkinter import *
from tkinter import ttk
from bs4 import BeautifulSoup
import requests
import webbrowser
from time import *

root = Tk()
root.configure(bg = 'black')



class ui(ttk.Label):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.master = master
        self.master.title("GYAt Search Engine")
        self.master.geometry("1366x768")
        

        
        search_frame = Frame(self, background='black')
        search_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        
        self.search_label = Label(search_frame, text="Enter Search Query:", bg = 'black', fg = 'white')
        self.search_label.grid(row=0, column=0, padx=(0, 5), pady=10, sticky="w")
        
        self.search_entry = Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, padx=(0, 5), pady=10, sticky="w")
        
        self.search_button = Button(search_frame, text="Search", command=self.perform_search)
        self.search_button.grid(row=0, column=2, padx=5, pady=10, sticky="w")

        self.results_tree = ttk.Treeview(self, columns=("URL", "Title"), style="Custom.Treeview")
        self.results_tree.heading("#0", text="Index")
        self.results_tree.heading("URL", text="URL")
        self.results_tree.heading("Title", text="Title")
        self.results_tree.column("#0", width=50)
        self.results_tree.column("URL", width=400)
        self.results_tree.column("Title", width=500)
        
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.results_tree.yview)
        self.results_tree.configure(yscroll=scrollbar.set)

        # Configure row and column weights to make Treeview full screen
        self.grid_rowconfigure(2, weight=1)  # Increase weight for the second row
        self.grid_columnconfigure(0, weight=1)

        self.results_tree.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
        scrollbar.grid(row=2, column=1, sticky="ns")

        # Configure style for the Treeview text and background color
        style = ttk.Style(self)
        style.configure("Custom.Treeview.Item",
                        foreground="white",  # Set the foreground color to white
                        background="black")  # Set the background color to black

        self.results_tree.tag_configure("Custom.Treeview.Item", foreground="white", background="black")

        self.results_tree.bind("<Double-1>", self.open_selected_url)



    def perform_search(self):
        query = self.search_entry.get()
        if query:
            search_results = self.search(query)
            self.display_results(search_results)

    def search(self, query):
        # Replace this with your preferred search engine URL
        search_url = f"https://www.google.com/search?q={query}"
        response = requests.get(search_url)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract URLs and titles
        results = []
        for index, result in enumerate(soup.find_all('a', href=True)):
            url = result['href']
            title = result.text
            results.append((url, title))
        return results

    def display_results(self, results):
        # Clear previous results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)

        # Display new results
        for index, (url, title) in enumerate(results, start=1):
            self.results_tree.insert("", "end", values=(url, title), iid=index, text=index, tags=("Custom.Treeview.Item",))

    def open_selected_url(self, event):
        selected_item = self.results_tree.selection()
        if selected_item:
            selected_index = int(selected_item[0])
            selected_url = self.results_tree.item(selected_index, 'values')[0]
            print(selected_url)
            selected_url = selected_url.replace('/search?', 'https://www.bing.com/search?')
            webbrowser.open(selected_url)


    logo_frame = Frame(root, background = 'black')
    logo_frame.pack()
    
    logo_label = Label(logo_frame)#, bg = 'black')
    logo_label.pack()
    
    logo_image = PhotoImage(file="logo.png") 
    logo_label = Label(logo_frame, image=logo_image)
    logo_label.image = logo_image 
    logo_label.pack()

clock = Label(root, font=('calibri', 40, 'bold'),
    background='purple',
    foreground='white')
clock.pack(anchor="nw", side = 'top')#, justify = 'left')

def time():
    string = strftime('%H:%M:%S %p')
    clock.config(text=string)
    clock.after(1000, time)

time()









def main():

    app_frame = ui(root)
    app_frame.pack(expand=True, fill="both")

    root.mainloop()

if __name__ == "__main__":
    main()

