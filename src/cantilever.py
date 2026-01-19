from dolfin import *
import sys

# Scaled variables
L = 1; W = 0.2
mu = 1
rho = 1
delta = W/4.0
gamma = 0.4*delta**2
beta = 1.25
lambda_ = beta
g = gamma

# Create mesh and define function space
mesh = BoxMesh(Point(0, 0, 0), Point(L, W, W), 10, 3, 3)
V = VectorFunctionSpace(mesh, 'P', 1)

# Define boundary condition
tol = 1E-14

def clamped_boundary(x, on_boundary):
    return on_boundary and x[0] < tol

bc = DirichletBC(V, Constant((0, 0, 0)), clamped_boundary)

# Define strain and stress

def epsilon(u):
    return 0.5*(grad(u) + grad(u).T)

def sigma(u):
    return lambda_*div(u)*Identity(d) + 2*mu*epsilon(u)

# Define variational problem
u = TrialFunction(V)
d = u.geometric_dimension()  # space dimension
v = TestFunction(V)
f = Constant((0, 0, -rho*g))
T = Constant((0, 0, 0))
a = inner(sigma(u), epsilon(v))*dx
L = dot(f, v)*dx + dot(T, v)*ds

# Compute solution
u = Function(V)
solve(a == L, u, bc)

# Save solution to file in VTK format
vtkfile = File('cantilever/solution.pvd')
vtkfile << u

# Compute magnitude of displacement
u_magnitude = sqrt(dot(u, u))
u_magnitude = project(u_magnitude, FunctionSpace(mesh, 'P', 1))
# print min/max displacement
min_disp = u_magnitude.vector().min()
max_disp = u_magnitude.vector().max()

# MPI-safe print
if MPI.rank(MPI.comm_world) == 0:
    print(f"Max displacement: {max_disp:.6f}")
    print(f"Min displacement: {min_disp:.6f}")
    print("Solution saved to cantilever/solution.pvd")
