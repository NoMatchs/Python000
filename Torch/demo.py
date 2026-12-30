# import torch

# # create a 0D tensor (scalar) from a Python integer
# tensor0d = torch.tensor(1)

# print(tensor0d)

# # create a 1D tensor (vector) from a Python list
# tensor1d = torch.tensor([1, 2, 3])

# print(tensor1d)

# # create a 2D tensor from a nested Python list
# tensor2d = torch.tensor([[1, 2], [3, 4]])

# print(tensor2d)

# # create a 3D tensor from a nested Python list
# tensor3d = torch.tensor([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# print(tensor3d)

import torch

# tensor1d = torch.tensor([1, 2, 3])

# print(tensor1d.dtype)

# floatvec = torch.tensor([1.0, 2.0, 3.0])
# print(floatvec.dtype)

# floatvec = tensor1d.to(torch.float32)
# print(floatvec.dtype)

tensor2d = torch.tensor([[1, 2, 3], [4, 5, 6]])
print(tensor2d)
print(tensor2d.shape)
