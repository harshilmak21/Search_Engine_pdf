import pickle
class IndexSaver :
    def save_pickle(self,file_path,data):
        with open(file_path,"wb") as file:
            pickle.dump(data,file)
        
    def load_pickle(self,file_path):
        with open(file_path,"rb") as file:
           data =  pickle.load(file)

        return data