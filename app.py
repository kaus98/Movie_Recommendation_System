from flask import Flask, redirect, url_for, request , render_template
import numpy as np 
from sklearn.metrics import pairwise_distances

app = Flask(__name__)
# Home Page
meta_data_imp = np.load('models/meta_data_imp.npy' ,allow_pickle = True)
meta_data = np.load('models/meta_data.npy' ,allow_pickle = True)
movie_corr = np.load('models/movie_correlation_complete.npy' , allow_pickle = True)
movie_corr_index = np.load('models/movie_correlation_complete_index.npy' , allow_pickle = True)
meta_data_lower = np.load('models/meta_data_names.npy' , allow_pickle = True)
def return_top_k(top_k= 20):
	return meta_data_imp[: top_k]

def return_movie(movie_id):
	data = meta_data[np.where(meta_data[:,4]  == movie_id)[0]]
	# print('Its ',np.where(meta_data[:,4]  == movie_id))
	# print(meta_data.shape)
	return data
def return_data(movie_id):
	data = meta_data_imp[np.where(meta_data_imp[:,5]  == movie_id)[0]]
	# print('Its ',np.where(meta_data[:,4]  == movie_id))
	# print(meta_data.shape)
	return data[0]
def return_similar_movies(movie_title , num_rec = 10):
    return movie_corr[np.where(movie_corr_index == movie_title)[0]][0]
def search_movie(result):
	positions = [result in s for s in meta_data_lower]
	return meta_data_imp[np.where(positions)[0]]
@app.route('/')
def home():
	data = return_top_k()
	return render_template('index.html' ,data = data)

@app.route('/about')
def about():
	return render_template('about.html')
	
@app.route('/search', methods=['GET', 'POST'])
def search():
	if request.method == 'POST':
		result = str(request.form['search_field']).lower()
		data = search_movie(result)
	# print(data)
	return render_template('search.html' ,data = data , result = result)
@app.route('/movie/<int:movie_id>')
def movie(movie_id):
	movie_details = return_movie(movie_id)
	rec_data = return_similar_movies(movie_id)
	rec_final = []
	for rec in rec_data:
		rec_final.append(return_data(rec))
	print('rec_data ',rec_data)
	print('rec_final ',rec_final)
	return render_template('movie.html' ,data = movie_details , rec_data = rec_final)

if __name__ == '__main__':
   app.run(debug = True)