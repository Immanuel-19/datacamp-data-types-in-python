cookies_jason_ate = set(['chocolate chip', 'oatmeal cream', 'peanut butter'])
cookies_hugo_ate = set(['chocolate chip', 'anzac'])

# commonalities

print(cookies_jason_ate.union(cookies_hugo_ate))
print(cookies_jason_ate.intersection(cookies_hugo_ate))

# differences 

print(cookies_jason_ate.difference(cookies_hugo_ate))
print(cookies_hugo_ate.difference(cookies_jason_ate))