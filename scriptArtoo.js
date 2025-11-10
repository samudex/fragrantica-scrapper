artoo.scrape('body', {

  name: {
    sel: 'h1',
    method: 'text'
  }, 

  designer: {
    sel: '#main-content > div:nth-child(1) > div.small-12.medium-12.large-9.cell > div > div:nth-child(2) > div:nth-child(1) > div:nth-child(2) > p > a > span',
    method: 'text'
  }, 

  gender: {
    sel: '#toptop > h1 > small', 
    method: 'text'
  },
  
  url: function() {
    return window.location.href;
  },
  

  picture: {
    sel: '#main-content > div:nth-child(1) > div.small-12.medium-12.large-9.cell > div > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div > div > picture > img',
    attr: 'src'
  },
}, artoo.saveCsv);