#include <bits/stdc++.h>
using namespace std;

int main()
{
    long long t ; cin >> t;
    while(t--)
    {
        long long n ; cin >> n;
        vector<int> v1(n);
        vector<int> v2(n);
        vector<int> v3(n);
        for (int &x : v1) cin >> x;
        for (int &x : v2) cin >> x;
        for (int &x : v3) cin >> x;
        long long a = 0;
        long long b = 0;
        for(int i=0; i<n; i++)
        {   
            int j;
            for (j=0;j<n;j++)
            {
                if (!(v1[(i+j)%n]<v2[j])) break;
            }
            if (j==n) a++;
        }
        for(int i=0; i<n; i++)
        {   
            int j;
            for (j=0;j<n;j++)
            {
                if (!(v3[(i+j)%n]>v2[j])) break;
            }
            if (j==n) b++;
        }
        cout << (a*b*n) << endl;
    }
    return 0;
}