#include <bits/stdc++.h>
#include <string>

using namespace std;

int main () 
{
    int t; cin >> t;
    while(t--)
    {   
        int len; cin >> len;
        string s; cin >> s;
        int diff = 0;
        for(int i=0;i<len-1;i++)
        {
            if(s[i]!=s[i+1]) diff++;
        }
        if(diff == 1) cout << 2 << endl;
        else cout << 1 << endl;
    }
    return 0;
}

