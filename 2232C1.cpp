#include<bits/stdc++.h>
using namespace std;

long long eval(string &u, int m, int x, int s) 
{
    long long ans = 0;
    long long t=0;
    for (char c: u)
    {
        if (c == 'I')
        {
            if(t<x)
            {
                ans++;
                t++;
            }
        }
        else if (c == 'E')
        {
            if (ans < t*s)
            {
                ans++;
            }
        }
        else 
        {
            if (m-->0)
            {
                if(t<x)
                {
                    ans++;
                    t++;
                }
            }
            else
            {
                if (ans < t*s)
                {
                    ans++;
                }
            }
        }
    } 
    return ans;
}
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while(t--){

        int n,x,s; cin >> n >> x >> s;
        string u; cin >> u;
        vector<int> v(x, s);
        int l = 0, r = 0;
        for(char c: u) if(c == 'A') r++;

        while(l < r)
        {
            int m = (l + r) / 2;

            long long a = eval(u, m, x, s), b = eval(u, m + 1, x, s);

            if(a < b) l = m + 1;
            else r = m;
        }

        cout << eval(u, l, x, s) << "\n";

    }
    return 0;

}