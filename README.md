# **Knowledge Model**

A simple conceptual model representing how learning grows over time.  
Knowledge is treated as having two components:

- **Understanding (U)** → real part  
- **Knowing (N)** → imaginary part  

So we write knowledge at time `t` as:


**K(t) = U(t) + i·N(t)**

>Note : This is a simple and basic assumption that I just came up with to get my head out of electronics for a while...

---

### **Initial Condition :**    

Let the starting value be **a**.

At time `t = 0`:

- `U(0) = a`
- `N(0) = 2a`

This follows the idea that we generally *know* more things than we truly *understand*.

So the initial knowledge is:


**K(0) = a + i·(2a)**

---

### **Update Rules :**

Learning grows by building on past knowledge.

- Understanding increases by adding the **real part** of previous knowledge.  
- Knowing increases by adding the **imaginary part** of previous knowledge.

Formally:

**U(t) = U(t-1) + Re(K(t-1))**  
**N(t) = N(t-1) + Im(K(t-1))**

And because:

`K(t-1) = U(t-1) + i·N(t-1)`

This simplifies to:

**U(t) = 2·U(t-1)**     
**N(t) = 2·N(t-1)**

Both components grow exponentially.

---

### **Total Knowledge :**

Knowledge accumulated up to time `t` can be written as:

**K_total = K(0) + K(1) + ... + K(t)**

Since each step doubles, the growth becomes very fast even for small `t`.

---

### **Example Growth :**   

Below is a sample plot showing how `U(t)`, `N(t)`, and `|K(t)|` grow,   
1. `10 steps:`

    ![Failed to load the image!](doc/plot(n_10).png "Loading...")

2. `100 steps:`

    ![Failed to load the image!](doc/plot(n_100).png "Loading...")   

---

### **Interpretation :**

- In the earliest steps, both U and N are small → everything feels simple.  
- As time progresses, N grows quickly → you *know* a lot but don’t fully understand it yet.  
- Eventually, U becomes large enough that the imbalance doesn’t feel overwhelming anymore.

This model is just a casual way to visualize how learning works:  
**slow at first, chaotic in the middle, and stable later on.**
