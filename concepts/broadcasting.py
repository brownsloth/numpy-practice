"""
Understand a (a,b,c,d) numpy array as a a x b 2d array with each cell being (c, d)
so if we have another 2d array of (c,d) we can just add it to all the patches above 
if we make it big enough by replicating it sideways and top to bottom!

This is broadcasting.
Works when smaller array gets aligned to all dimensions of the larger one when looked at from the right 
in the larger one.

"""
