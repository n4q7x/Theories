from itertools import product

signature = {("R", 2)}

'''

The structure of forward-chaining is essentially:

You have terms, and formation rules.

A formation rule can be abstractly regarded as a typed function of finite arity.

By taking the relevant product of its input element, you can apply it to all available terms.

If we have a constraint, we filter the results at the end.

We have to have a constraint to avoid infinite loops.

'''

terms = set()

'''
A rule should have the form "if this, then that".
It needs to be able to assess if the condition is upheld,
and it needs to be able to extract something relevant from the input
in order to construct the output from it.
'''

'''
With regards to FOL, if our terms are just variables, the algorithm is:

'''

def generate(terms, rules, depth):
    change = False
    for rule in rules:
        arity = rule["arity"]
        condition = rule["condition"]
        construction = rule["construction"]

        for tup in product(terms, repeat=arity):
            if condition(tup):
                new_term = construction(tup)
                if new_term not in terms and depth(new_term) <= depth:
                    change = True
                    terms.add(new_term)

    if change:
        return generate(terms, rules, depth)
    else:
        return terms






def fixed_point(terms, rules, depth):
  for rule in rules:
    phi = rule["condition"]
    f = rule["construction"]
    







def enumerate_atomic_formulae(signature, variables):
  '''returns a set of trees (nested tuples)'''
  atomic_formulae = set()
  for entry in signature:
    symb = entry[0]
    arity = entry[1]
    
    atomic_formulae.update(product(symb, product(variables, repeat=arity)))
  return atomic_formulae

  def enumerate_composite_formulae(formulae, variables, 
