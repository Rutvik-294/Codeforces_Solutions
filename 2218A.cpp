#include <bits/stdc++.h>
using namespace std;

int main() 
{
    int t; cin >> t;
    while(t--) 
    {
        int n;  cin >> n;
        vector<int> v(n);
        for(int &x :v) cin >> x;

        int target = 100;

        if (std::find(v.begin(), v.end(), target) != v.end()) {
            std::cout << "YES" << std::endl;
        } else {
            std::cout << "NO" << std::endl;
        }
    }
    return 0;
}
