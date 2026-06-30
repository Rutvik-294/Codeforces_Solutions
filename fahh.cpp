#include<iostream>
#include<vector>
using namespace std;

int main()
{
    int t; cin >> t;
    while(t--)
    {
        int n; cin >> n;
        vector<long long> v(n);
        for(long long &x : v)
            cin >> x;
        long long p = v[0];
        long long excess = 0;
        for(int i=0;i<n;i++)
        {   
            cout << p <<" "; 
            if(i==n-1) break;          
            excess += v[i+1];
            
            long long old_p = p;
            p = min(p, (excess + old_p * (long long)(i+1)) / (long long)(i+2));
            excess = excess + (old_p - p) * (long long)(i+1) - p;
        }
        cout << endl;    
    }
}
