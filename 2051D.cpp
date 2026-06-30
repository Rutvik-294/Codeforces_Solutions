#include <bits/stdc++.h>
using namespace std;

int main() 
{
    int t; cin >> t;
    while(t--)
    {
        int n;
        long long x,y,count=0 ; cin >> n >> x >> y;
        vector<long long> v(n);
        for(long long &z : v) cin >> z;
        long long sum = 0;
        for(long long &z : v) sum += z;
        long long j=0,a=0;
        sort(v.begin(),v.end());
        for (int i=n-1; i>-1; i--)
        {
            while(j<n && sum - (v[i]+v[j]) >= x) j+= 1;
            a += (n-j);
        }

        for (int i=0;i<n;i++)
        {
            if(sum - (2*v[i]) < x) a-=1;
        }
        
        a /= 2;

        long long z=0,b=0;
        
        for (int i=n-1; i>-1; i--)
        {
            while(z<n && sum - (v[i]+v[z]) >= y+1) z+= 1;
            b += (n-z);
        }

        for (int i=0;i<n;i++)
        {
            if(sum - (2*v[i]) < y+1) b-=1;
        }
        
        b /= 2;
        cout << b-a << endl;
    }
    return 0;
}