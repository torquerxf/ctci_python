# Given an image represented by an NxN matrix, where each pixel in the image is 4 bytes, write a method to rotate the image by 90 degrees. Can you do this in place?

def rotate(image):
    # App. -> rotate by 90 means reverse vertically and then transpose
    n = len(image)
    image.reverse()
    for i in range(n):
        for j in range(i+1, n):
            image[i][j], image[j][i] = image[j][i], image[i][j]

    return image

image = [[1, 2, 3, 4],
         [5, 6, 7, 8],
         [9, 0, 1, 2],
         [3, 4, 5, 6]]
print(rotate(image))